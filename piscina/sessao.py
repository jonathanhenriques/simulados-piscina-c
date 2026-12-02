"""Sessões independentes, prazo e arquivos da pessoa estudante."""
import fcntl
import json
import random
import shlex
import time
from dataclasses import dataclass, field
from itertools import count

from .banco import FORMATOS_DE_TESTE
from .catalogo import BANCO_POR_DIFICULDADE, FAIXAS_PROVA, PROVA_LOCAL, grupos_do_perfil
from .corretor import SEPARADOR_TEXTO, esperado_visivel
from .solucoes import copiar_solucao
from .unificado import comando_compilacao_exercicio, formatar_subject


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


def sortear_prova(anterior):
    anteriores = set(anterior) if isinstance(anterior, list) else set()
    fila = []
    for dificuldade, quantidade in FAIXAS_PROVA:
        banco = BANCO_POR_DIFICULDADE[dificuldade]
        novos = [nome for nome in banco if nome not in anteriores]
        escolhidos = random.sample(novos, min(quantidade, len(novos)))
        faltam = quantidade - len(escolhidos)
        if faltam:
            repetidos = [nome for nome in banco if nome in anteriores]
            escolhidos.extend(random.sample(repetidos, faltam))
            random.shuffle(escolhidos)
        fila.extend(escolhidos)
    return fila


def sortear(perfil, anterior=None):
    if perfil == PROVA_LOCAL:
        return sortear_prova(anterior)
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


def criar(pasta, nome, exercicios, pontos=0, minutos=None):
    inicio = time.time()
    prazo = None if minutos is None else inicio + minutos * 60
    sessao = Sessao(nome, exercicios, pontos, prazo)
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


def criar_sorteada(pasta, perfil):
    nome, minutos, pontos, _ = perfil
    sorteios = pasta / ".ultimos-sorteios.json"
    with (pasta / ".sorteio.lock").open("a") as trava:
        fcntl.flock(trava, fcntl.LOCK_EX)
        try:
            ultimos = json.loads(sorteios.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            ultimos = {}
        if not isinstance(ultimos, dict):
            ultimos = {}
        exercicios = sortear(perfil, ultimos.get(nome))
        ultimos[nome] = exercicios
        temporario = sorteios.with_suffix(".tmp")
        temporario.write_text(json.dumps(ultimos) + "\n", encoding="utf-8")
        temporario.replace(sorteios)
        return criar(pasta, nome, exercicios, pontos, minutos)


def comando_compilacao(exercicio):
    return comando_compilacao_exercicio(exercicio)


def enunciado(exercicio, idioma, *, no_terminal=False, com_pasta=True):
    if no_terminal:
        return formatar_subject(exercicio, idioma, no_terminal=True)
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
        f"{nome_label}  {exercicio.nome}",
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


def preparar(pasta, exercicio, *, com_solucoes=False):
    caminho = caminho_enunciado(pasta, exercicio)
    subjects = caminho.parent
    subjects.mkdir(parents=True, exist_ok=True)
    entrega = pasta / "rendu" / exercicio.nome
    if not caminho.exists():
        caminho.write_text(enunciado(exercicio, "pt", no_terminal=True), encoding="utf-8")
    if exercicio.anexo:
        nome, conteudo = exercicio.anexo
        caminho = subjects / nome
        if not caminho.exists():
            caminho.write_text(conteudo, encoding="utf-8")
    if com_solucoes:
        copiar_solucao(pasta, exercicio)
    return subjects, entrega


def guardar_trace(pasta, exercicio, resultado, nivel, tentativa):
    for numero in count(tentativa):
        destino = pasta / "traces" / f"{nivel}-{numero}_{exercicio.nome}.trace"
        try:
            with destino.open("x", encoding="utf-8") as arquivo:
                arquivo.write(resultado.texto())
            return destino
        except FileExistsError:
            continue
