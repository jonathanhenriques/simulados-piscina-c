"""Sessões independentes, prazo e arquivos da pessoa estudante."""
import fcntl
import json
import random
import shlex
import time
from dataclasses import dataclass, field
from itertools import count

from .catalogo import (
    PROVA_EXTRAS, PROVA_FACEIS_MIN, PROVA_LOCAL, PROVA_POR_DIFICULDADE, PROVA_QUANTIDADE, PROVA_VARIADOS, RECORTES_PROVA,
    grupos_do_perfil,
)
from .corretor import SEPARADOR_TEXTO, esperado_visivel
from .solucoes import arquivos_esperados, copiar_solucao
from .titulos import nome_exibido
from .provas42 import EXAME_POR_EXERCICIO, rotulo_estilo_exame
from .unificado import (
    DIFICULDADES_UNIFICADAS, FORMATOS_UNIFICADOS, MODULO_DO_EXERCICIO, NOMES_INGLES, ROTULO_DIFICULDADE,
    comando_compilacao_exercicio,
)
from .variacoes import VARIACOES_POR_ID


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
    encerramento: str = ""
    tentativas: list[dict] = field(default_factory=list)

    @property
    def treino(self):
        return self.prazo is None

    @property
    def resolvidos(self):
        return sum(tentativa["passou"] for tentativa in self.tentativas)

    @property
    def pulados(self):
        return sum(tentativa["pulou"] for tentativa in self.tentativas)

    @property
    def nivel(self):
        return self.resolvidos + self.pulados

    def registrar_tentativa(self, *, passou=False, pulou=False):
        nivel = self.nivel
        self.tentativas.append({
            "nivel": nivel, "nome": self.exercicios[nivel], "passou": passou, "pulou": pulou,
        })
        if (passou or pulou) and nivel + 1 == len(self.exercicios):
            self.encerramento = "completa"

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
    anteriores = set(anterior) if isinstance(anterior, list) else set()

    def escolher(candidatos, quantidade):
        embaralhados = random.sample(candidatos, len(candidatos))
        return sorted(embaralhados, key=anteriores.__contains__)[:quantidade]

    if recorte in (None, "all"):
        fila = []
        for nivel, quantidade in PROVA_POR_DIFICULDADE.items():
            candidatos = [nome for nome, dificuldade in DIFICULDADES_UNIFICADAS.items() if dificuldade == nivel]
            if len(candidatos) < quantidade:
                raise ValueError(f"Exercícios insuficientes no nível {nivel}.")
            fila.extend(escolher(candidatos, quantidade))
        return fila

    if recorte == PROVA_VARIADOS:
        candidatos, extras = RECORTES_PROVA["all"][1], ()
    else:
        candidatos, extras = RECORTES_PROVA[recorte]
    quantidade_extras = PROVA_EXTRAS if extras else 0
    faceis = [nome for nome in candidatos if DIFICULDADES_UNIFICADAS[nome] == "easy"]
    inicio = escolher(faceis, PROVA_FACEIS_MIN)
    restantes = [nome for nome in candidatos if nome not in inicio]
    fila = inicio + escolher(restantes, PROVA_QUANTIDADE - quantidade_extras - len(inicio))
    fila.extend(escolher(extras, quantidade_extras))
    random.shuffle(fila)
    ordem = tuple(PROVA_POR_DIFICULDADE)
    return sorted(fila, key=lambda nome: ordem.index(DIFICULDADES_UNIFICADAS[nome]))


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


def formatar_enunciado_linux(exercicio, *, treino=False):
    arquivos = arquivos_esperados(exercicio)
    variacao = VARIACOES_POR_ID.get(exercicio.nome)
    nome_catalogo = NOMES_INGLES.get(exercicio.nome, exercicio.nome)
    permitidas = ", ".join(exercicio.permitidas) or "nenhuma"
    cabecalho = all(arquivo.endswith(".h") for arquivo in arquivos)
    programa = not exercicio.prototipo and not cabecalho
    linhas = [
        f"Nome do exercício: {variacao.titulo_completo() if variacao else exercicio.nome}",
        f"Arquivos esperados: {', '.join(arquivos)}",
        f"Funções permitidas: {permitidas}",
        "",
        exercicio.pt,
    ]
    if exercicio.prototipo:
        linhas += ["", "A função deve ser declarada da seguinte forma.", "", f"{exercicio.prototipo};"]
    if exercicio.casos:
        exemplos = exercicio.casos[:3]
        linhas += ["", "Exemplo" if len(exemplos) == 1 else "Exemplos", ""]
        formato = variacao.formato if variacao else FORMATOS_UNIFICADOS.get(nome_catalogo)
        if formato:
            linhas += [formato[0], ""]
        for caso in exemplos:
            if programa and caso.stdin is None and not exercicio.argv0 and not caso.arquivos:
                comando = shlex.join((f"./{exercicio.nome}", *caso.entrada))
                saida = caso.saida.decode("ascii").replace("\n", "$\n").removesuffix("\n")
                linhas += [f"$ {comando} | cat -e", saida or "(sem saída)", ""]
            else:
                if programa:
                    comando = shlex.join((caso.argv0 or exercicio.argv0 or f"./{exercicio.nome}", *caso.entrada))
                    linhas.append(f"$ {comando}")
                elif caso.entrada:
                    valores = ", ".join(esperado_visivel(arg.encode("utf-8")) for arg in caso.entrada)
                    linhas.append(f"Valores de teste: {valores}")
                if caso.stdin is not None:
                    linhas.append(f"Entrada padrão: {esperado_visivel(caso.stdin)}")
                for arquivo, conteudo in caso.arquivos:
                    linhas.append(f"Arquivo de teste {arquivo}: {esperado_visivel(conteudo.encode())}")
                linhas += [f"Resultado esperado: {esperado_visivel(caso.saida)}", ""]
        if treino and programa and any(caso.stdin is None for caso in exemplos):
            linhas += ["No exemplo, $ marca a quebra de linha exibida por cat -e.", ""]

    if linhas[-1]:
        linhas.append("")
    titulo = variacao.titulo_completo() if variacao else nome_exibido(nome_catalogo)
    linhas += [SEPARADOR_TEXTO, f"Título: {titulo}"]
    modulo = MODULO_DO_EXERCICIO.get(variacao.base if variacao else nome_catalogo, "—")
    dificuldade = ROTULO_DIFICULDADE[variacao.dificuldade if variacao else DIFICULDADES_UNIFICADAS.get(nome_catalogo, "medium")]
    linhas.append(f"Módulo: {modulo} · Dificuldade: {dificuldade}")
    if nome_catalogo in EXAME_POR_EXERCICIO:
        estilo = rotulo_estilo_exame(EXAME_POR_EXERCICIO[nome_catalogo])
        if modulo != estilo:
            linhas.append(estilo)
    if exercicio.anexo:
        linhas.append(f"Cabeçalho fornecido: {exercicio.anexo[0]}")
    if programa:
        linhas.append("Entrega de programa. Inclua main.")
    elif cabecalho:
        linhas.append("Entrega de cabeçalho (.h). Não inclua main.")
    elif exercicio.prototipo:
        linhas.append("Entrega de função. O corretor fornece a main de teste.")
    linhas += [
        f"Pasta de entrega: rendu/{exercicio.nome}/",
        f"Compilação local: {comando_compilacao(exercicio)}",
    ]
    return "\n".join(linhas) + "\n"


def caminho_enunciado(pasta, exercicio):
    return pasta / "subjects" / exercicio.nome / f"subject.{exercicio.nome}.txt"


def preparar(pasta, exercicio, *, com_solucoes=False, treino=False):
    caminho = caminho_enunciado(pasta, exercicio)
    subjects = caminho.parent
    subjects.mkdir(parents=True, exist_ok=True)
    entrega = pasta / "rendu" / exercicio.nome
    if not caminho.exists():
        caminho.write_text(formatar_enunciado_linux(exercicio, treino=treino), encoding="utf-8")
    if exercicio.anexo:
        nome, conteudo = exercicio.anexo
        caminho = subjects / nome
        if not caminho.exists():
            caminho.write_text(conteudo, encoding="utf-8")
    if com_solucoes:
        copiar_solucao(pasta, exercicio)
    return subjects, entrega


def guardar_trace(pasta, exercicio, resultado, nivel, tentativa, *, com_dicas=True, comando="grademe"):
    def secao(titulo):
        return f"= {titulo} " + "=" * max(4, 54 - len(titulo))

    arquivos = exercicio.obrigatorios or (exercicio.arquivo,)
    linhas = [secao(exercicio.nome), f"$> {comando}"]
    if comando == "grademe":
        linhas += ["", secao("Arquivos da entrega"), *arquivos]
    if resultado.comandos:
        linhas += ["", secao("Compilação"), *(f"$> {shlex.join(comando)}" for comando in resultado.comandos)]
    ultimo = len(exercicio.casos) if resultado.passou else (resultado.teste_falhou or 0)
    for numero, caso in enumerate(exercicio.casos[:ultimo], 1):
        linhas += ["", secao(f"Teste {numero} de {len(exercicio.casos)}")]
        if exercicio.prototipo or (exercicio.varios_arquivos and exercicio.corpo_teste):
            argumentos = " ".join(esperado_visivel(a.encode("utf-8")) for a in caso.entrada)
            linhas.append(f"Teste do corretor · Valores do teste  {argumentos or '()'}")
        else:
            linhas.append(f"$> {shlex.join((caso.argv0 or exercicio.argv0 or f'./{exercicio.nome}', *caso.entrada))}")
        if caso.stdin is not None:
            linhas.append(f"Entrada padrão  {esperado_visivel(caso.stdin)}")
        if numero != resultado.teste_falhou:
            linhas.append("Diff OK")
        elif resultado.diff:
            esperado, recebido = resultado.diff
            linhas += ["--- Esperado", "+++ Recebido", f"- {esperado}", f"+ {recebido}", "Diff KO"]
    linhas += ["", secao("Resultado da tentativa"), resultado.texto(com_dicas=com_dicas).rstrip()]
    texto = "\n".join(linhas) + "\n"
    for numero in count(tentativa):
        destino = pasta / "traces" / f"{nivel}-{numero}_{exercicio.nome}.trace"
        try:
            with destino.open("x", encoding="utf-8") as arquivo:
                arquivo.write(texto)
            return destino
        except FileExistsError:
            continue
