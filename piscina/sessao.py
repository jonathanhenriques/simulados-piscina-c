"""Sessões independentes, prazo e arquivos da pessoa estudante."""
import fcntl
import json
import random
import shlex
import time
from dataclasses import dataclass, field
from itertools import count

from .banco import FORMATOS_DE_TESTE
from .catalogo import (
    PROVA_EXTRAS, PROVA_FACEIS_MIN, PROVA_LOCAL, PROVA_QUANTIDADE, PROVA_VARIADOS, RECORTES_PROVA,
    grupos_do_perfil,
)
from .corretor import SEPARADOR_TEXTO, esperado_visivel
from .solucoes import copiar_solucao
from .titulos import titulo_exercicio
from .unificado import DIFICULDADES_UNIFICADAS, comando_compilacao_exercicio, formatar_subject


ENCERRAMENTOS = {
    "completa": "Concluída",
    "manual": "Encerrada",
    "prazo": "Tempo esgotado",
}


@dataclass
class Sessao:
    nome: str
    exercicios: list[str]
    pontos: int
    prazo: float | None
    recorte: str | None = None
    inicio: float = field(default_factory=time.monotonic)
    resolvidos: int = 0
    encerramento: str = ""
    tentativas: list[dict] = field(default_factory=list)

    @property
    def treino(self):
        return self.prazo is None

    @property
    def nota(self):
        return min(self.resolvidos * self.pontos, 100)

    @property
    def expirou(self):
        return self.prazo is not None and time.time() >= self.prazo

    def estado(self):
        if self.encerramento:
            return ENCERRAMENTOS[self.encerramento]
        return ENCERRAMENTOS["prazo"] if self.expirou else "Em andamento"


def sortear_prova(recorte, anterior=None):
    if recorte == PROVA_VARIADOS:
        candidatos, extras = RECORTES_PROVA["all"][1], ()
        quantidade_extras = 0
    else:
        candidatos, extras = RECORTES_PROVA[recorte]
        quantidade_extras = PROVA_EXTRAS
    anteriores = set(anterior) if isinstance(anterior, list) else set()

    def escolher(candidatos, quantidade):
        embaralhados = random.sample(candidatos, len(candidatos))
        return sorted(embaralhados, key=anteriores.__contains__)[:quantidade]

    faceis = [nome for nome in candidatos if DIFICULDADES_UNIFICADAS[nome] == "easy"]
    inicio = escolher(faceis, PROVA_FACEIS_MIN)
    restantes = [nome for nome in candidatos if nome not in inicio]
    fila = inicio + escolher(restantes, PROVA_QUANTIDADE - quantidade_extras - len(inicio))
    fila.extend(escolher(extras, quantidade_extras))
    random.shuffle(fila)
    ordem = {"easy": 0, "medium": 1, "hard": 2}
    return sorted(fila, key=lambda nome: ordem[DIFICULDADES_UNIFICADAS[nome]])


def sortear(perfil, anterior=None):
    niveis = len(perfil[3])
    opcoes = [list(nomes) for nomes in grupos_do_perfil(perfil)]
    if isinstance(anterior, list) and anterior and len(opcoes[0]) > 1:
        opcoes[0] = [nome for nome in opcoes[0] if nome != anterior[0]]
    for candidatos in opcoes:
        random.shuffle(candidatos)

    def selecionar(escolhidos):
        if len(escolhidos) == niveis:
            return escolhidos if escolhidos != anterior else None
        for nome in opcoes[len(escolhidos)]:
            if nome not in escolhidos:
                caminho = selecionar([*escolhidos, nome])
                if caminho is not None:
                    return caminho
        return None

    caminho = selecionar([])
    if caminho is None:
        raise ValueError("O perfil não tem exercícios distintos suficientes para preencher todos os níveis.")
    return caminho


def criar(pasta, nome, exercicios, pontos=0, minutos=None, *, recorte=None):
    inicio = time.time()
    prazo = None if minutos is None else inicio + minutos * 60
    sessao = Sessao(nome, exercicios, pontos, prazo, recorte=recorte)
    prefixo = "t" if sessao.treino else "p"
    for numero in count(1):
        destino = pasta / f"{prefixo}{numero:02}"
        try:
            destino.mkdir(mode=0o700)
            break
        except FileExistsError:
            continue
    for pasta_interna in ("rendu", "subjects", "traces"):
        (destino / pasta_interna).mkdir()
    return destino, sessao


def criar_sorteada(pasta, perfil, *, recorte=None):
    nome, minutos, pontos = perfil[:3]
    sorteios = pasta / ".ultimos-sorteios.json"
    with (pasta / ".sorteio.lock").open("a") as trava:
        fcntl.flock(trava, fcntl.LOCK_EX)
        try:
            ultimos = json.loads(sorteios.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            ultimos = {}
        if not isinstance(ultimos, dict):
            ultimos = {}
        anterior = ultimos.get(nome)
        exercicios = sortear_prova(recorte, anterior) if perfil == PROVA_LOCAL else sortear(perfil, anterior)
        ultimos[nome] = exercicios
        temporario = sorteios.with_suffix(".tmp")
        temporario.write_text(json.dumps(ultimos) + "\n", encoding="utf-8")
        temporario.replace(sorteios)
        return criar(pasta, nome, exercicios, pontos, minutos, recorte=recorte)


def comando_compilacao(exercicio):
    return comando_compilacao_exercicio(exercicio)


def enunciado(exercicio, idioma, *, no_terminal=False, com_pasta=True, treino=False):
    if no_terminal:
        return formatar_subject(exercicio, idioma, no_terminal=True, treino=treino)
    pt = idioma == "pt"
    regras = exercicio.pt if pt else exercicio.en
    arquivos = (
        exercicio.arquivo or ", ".join(exercicio.obrigatorios)
        or ("arquivos .c e .h necessários" if pt else "required .c and .h files")
    )
    permitidas = ", ".join(exercicio.permitidas) or ("nenhuma" if pt else "none")
    arquivo_label = "Entrega" if pt else "Submission"
    funcao_label = "Funções externas permitidas" if pt else "Allowed external functions"
    nome_label = "Nome do exercício" if pt else "Assignment name"
    arquivo_esperado_label = "Arquivos esperados" if pt else "Expected files"
    linhas = [
        f"{nome_label}  {titulo_exercicio(exercicio.nome, idioma)}",
        f"{arquivo_esperado_label}  {arquivos}",
        f"{funcao_label}  {permitidas}",
    ]
    if com_pasta:
        linhas.append(f"{arquivo_label}  rendu/{exercicio.nome}/")
    linhas += ["", regras, ""]
    if no_terminal:
        linhas = [
            f"Nome do exercício: {exercicio.nome}",
            f"Arquivos esperados: {arquivos}",
            f"Funções permitidas: {permitidas}",
            SEPARADOR_TEXTO, "", regras, "",
        ]
    if exercicio.prototipo:
        linhas += ["Protótipo" if pt else "Prototype", exercicio.prototipo + ";", ""]
        if no_terminal:
            instrucao = "Entrega de função. Não inclua main."
        elif pt:
            instrucao = "Entregue a função pedida. O corretor fornece a main de teste."
        else:
            instrucao = "Submit the requested function. The grader supplies the test main."
        linhas += [instrucao, ""]
    elif no_terminal:
        linhas += ["Entrega de programa. Inclua main.", ""]
    if exercicio.anexo:
        titulo = "Anexo fornecido" if pt else "Provided header"
        linhas += [f"{titulo}  {exercicio.anexo[0]}", ""]
    if no_terminal:
        linhas += ["Compilação", f"  {comando_compilacao(exercicio)}", "", SEPARADOR_TEXTO]
    elif pt:
        linhas += ["O corretor compila com -Wall -Wextra -Werror.", ""]
    linhas.append("Exemplos" if pt else "Examples")
    formato = FORMATOS_DE_TESTE.get(exercicio.nome.removeprefix("ft_"))
    if formato:
        linhas.append(formato[0 if pt else 1])
    if exercicio.prototipo:
        entrada = "Valores de entrada" if pt else "Input values"
    else:
        entrada = "Argumentos" if pt else "Arguments"
    saida = "Resultado" if pt else "Result"
    sem = "sem argumentos" if pt else "no arguments"
    for caso in exercicio.casos[:2]:
        if no_terminal and not exercicio.prototipo and caso.stdin is None:
            comando = shlex.join((f"./{exercicio.nome}", *caso.entrada))
            saida_exemplo = caso.saida.decode("ascii").replace("\n", "$\n").rstrip("\n")
            linhas += [f"{comando} | cat -e", saida_exemplo or "(sem saída)", ""]
            continue
        valores = ", ".join(esperado_visivel(x.encode("utf-8")) for x in caso.entrada)
        linhas.append(f"{entrada}  {valores or sem}")
        if caso.stdin is not None:
            rotulo = "Entrada padrão" if no_terminal else "Stdin"
            linhas.append(f"{rotulo}  {esperado_visivel(caso.stdin)}")
        linhas.append(f"{saida}  {esperado_visivel(caso.saida)}")
    if no_terminal:
        if linhas[-1]:
            linhas.append("")
        linhas += [SEPARADOR_TEXTO, "Dicas"]
        dica = DICAS.get(exercicio.nome, "Teste os exemplos do enunciado antes de enviar sua solução.")
        linhas.append(f"- {dica}")
        if not exercicio.prototipo and any(c.entrada for c in exercicio.casos):
            linhas.append("- argc inclui o nome do programa. O primeiro argumento de texto está em argv[1].")
        if not exercicio.prototipo and any(c.stdin is None for c in exercicio.casos[:2]):
            linhas.append("- O sinal $ indica uma quebra de linha na saída de cat -e.")
    return "\n".join(linhas) + "\n"


def caminho_enunciado(pasta, exercicio):
    return pasta / "subjects" / exercicio.nome / f"subject.{exercicio.nome}.txt"


def preparar(pasta, exercicio, *, com_solucoes=False, treino=False):
    caminho = caminho_enunciado(pasta, exercicio)
    subjects = caminho.parent
    subjects.mkdir(parents=True, exist_ok=True)
    entrega = pasta / "rendu" / exercicio.nome
    if not caminho.exists():
        caminho.write_text(enunciado(exercicio, "pt", no_terminal=True, treino=treino), encoding="utf-8")
    if exercicio.anexo:
        nome, conteudo = exercicio.anexo
        caminho = subjects / nome
        if not caminho.exists():
            caminho.write_text(conteudo, encoding="utf-8")
    if com_solucoes:
        copiar_solucao(pasta, exercicio)
    return subjects, entrega


def guardar_trace(pasta, exercicio, resultado, nivel, tentativa, *, com_dicas=True):
    for numero in count(tentativa):
        destino = pasta / "traces" / f"{nivel}-{numero}_{exercicio.nome}.trace"
        try:
            with destino.open("x", encoding="utf-8") as arquivo:
                arquivo.write(resultado.texto(com_dicas=com_dicas))
            return destino
        except FileExistsError:
            continue
