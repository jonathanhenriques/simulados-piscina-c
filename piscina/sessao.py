"""Sessões independentes, prazo e arquivos da pessoa estudante."""
import json
import math
import random
import time
from dataclasses import asdict, dataclass, field
from uuid import uuid4

from .banco import FORMATOS_DE_TESTE
from .catalogo import BANCO, grupos_do_perfil
from .corretor import esperado_visivel
from .idioma import tr


ENCERRAMENTOS = {
    "completa": ("Concluída", "Completed"),
    "manual": ("Encerrada", "Finished"),
    "prazo": ("Tempo esgotado", "Time is up"),
}


@dataclass
class Sessao:
    nome: str
    exercicios: list[str]
    pontos: int
    inicio: float
    prazo: float | None
    idioma: str = "pt"
    resolvidos: int = 0
    encerramento: str = ""
    alternativas: list[str] = field(default_factory=list)
    erros_seguidos: int = 0
    proxima_tentativa: float = 0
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
            return tr(*ENCERRAMENTOS[self.encerramento])
        return tr(*ENCERRAMENTOS["prazo"]) if self.expirou else tr("Em andamento", "In progress")


def sortear(perfil):
    niveis = len(perfil[3])
    opcoes = [list(nomes) for nomes in grupos_do_perfil(perfil)]
    for candidatos in opcoes:
        random.shuffle(candidatos)

    def selecionar(escolhidos):
        if len(escolhidos) == niveis:
            return escolhidos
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


def criar(pasta, nome, exercicios, pontos=0, minutos=None, alternativas=()):
    inicio = time.time()
    prazo = None if minutos is None else inicio + minutos * 60
    sessao = Sessao(nome, exercicios, pontos, inicio, prazo, alternativas=list(alternativas))
    destino = pasta / "sessoes" / (time.strftime("%Y%m%d-%H%M%S") + "-" + uuid4().hex[:8])
    destino.mkdir(parents=True, mode=0o700)
    for nome_pasta in ("rendu", "subjects", "traces"):
        (destino / nome_pasta).mkdir()
    salvar(destino, sessao)
    return destino, sessao


def salvar(pasta, sessao):
    temporario = pasta / "sessao.tmp"
    temporario.write_text(json.dumps(asdict(sessao), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporario.replace(pasta / "sessao.json")


def ler(arquivo):
    sessao = Sessao(**json.loads(arquivo.read_text(encoding="utf-8")))
    if (
        not isinstance(sessao.nome, str) or not isinstance(sessao.exercicios, list)
        or not sessao.exercicios
        or any(not isinstance(nome, str) or nome not in BANCO for nome in sessao.exercicios)
        or not isinstance(sessao.pontos, int) or sessao.pontos < 0
        or not isinstance(sessao.inicio, (int, float)) or not math.isfinite(sessao.inicio)
        or (sessao.prazo is not None and (
            not isinstance(sessao.prazo, (int, float)) or not math.isfinite(sessao.prazo)
        ))
        or not isinstance(sessao.alternativas, list)
        or any(not isinstance(nome, str) or nome not in BANCO for nome in sessao.alternativas)
        or not isinstance(sessao.erros_seguidos, int) or sessao.erros_seguidos < 0
        or not isinstance(sessao.proxima_tentativa, (int, float)) or not math.isfinite(sessao.proxima_tentativa)
        or not isinstance(sessao.tentativas, list)
        or sessao.idioma not in ("pt", "en")
        or not isinstance(sessao.resolvidos, int)
        or not 0 <= sessao.resolvidos <= len(sessao.exercicios)
        or sessao.encerramento not in ("", *ENCERRAMENTOS)
        or (not sessao.encerramento and sessao.resolvidos == len(sessao.exercicios))
    ):
        raise ValueError("estado de sessão inválido")
    return sessao


def listar(raiz):
    sessoes = []
    for arquivo in (raiz / "sessoes").glob("*/sessao.json"):
        try:
            sessao = ler(arquivo)
        except (OSError, TypeError, ValueError):
            print(tr(f"Não foi possível abrir {arquivo}. Os arquivos da sessão foram preservados.",
                     f"Could not read {arquivo}. Session files were preserved."))
            continue
        if sessao.encerramento:
            continue
        if sessao.expirou:
            arquivo.unlink(missing_ok=True)
            print(tr(f"{sessao.nome} terminou pelo prazo. Entregas e traces em {arquivo.parent}.",
                     f"{sessao.nome} reached its deadline. Files and traces are in {arquivo.parent}."))
            continue
        sessoes.append((arquivo.parent, sessao))
    return sorted(sessoes, key=lambda item: item[1].inicio, reverse=True)


def enunciado(exercicio, idioma):
    pt = idioma == "pt"
    regras = exercicio.pt if pt else exercicio.en
    arquivos = (
        exercicio.arquivo or ", ".join(exercicio.obrigatorios)
        or ("arquivos .c e .h necessários" if pt else "required .c and .h files")
    )
    permitidas = ", ".join(exercicio.permitidas) or ("nenhuma" if pt else "none")
    arquivo_label = "Entrega" if pt else "Submission"
    funcao_label = "Funções externas permitidas" if pt else "Allowed external functions"
    linhas = [
        exercicio.nome, "", f"{arquivo_label}  rendu/{exercicio.nome}/  ({arquivos})",
        f"{funcao_label}  {permitidas}", "", regras, "",
    ]
    if exercicio.prototipo:
        linhas += ["Protótipo" if pt else "Prototype", exercicio.prototipo + ";", ""]
    if exercicio.anexo:
        titulo = "Anexo fornecido" if pt else "Provided header"
        linhas += [f"{titulo}  {exercicio.anexo[0]}", ""]
    linhas.append("Exemplos" if pt else "Examples")
    formato = FORMATOS_DE_TESTE.get(exercicio.nome)
    if formato:
        linhas.append(formato[0 if pt else 1])
    if exercicio.prototipo:
        entrada = "Valores de entrada" if pt else "Input values"
    else:
        entrada = "Argumentos" if pt else "Arguments"
    saida = "Resultado" if pt else "Result"
    sem = "sem argumentos" if pt else "no arguments"
    for caso in exercicio.casos[:2]:
        valores = ", ".join(esperado_visivel(x.encode("utf-8")) for x in caso.entrada)
        linhas.append(f"{entrada}  {valores or sem}")
        if caso.stdin is not None:
            linhas.append(f"Stdin  {esperado_visivel(caso.stdin)}")
        linhas.append(f"{saida}  {esperado_visivel(caso.saida)}")
    return "\n".join(linhas) + "\n"


def preparar(pasta, exercicio):
    subjects = pasta / "subjects" / exercicio.nome
    subjects.mkdir(parents=True, exist_ok=True)
    entrega = pasta / "rendu" / exercicio.nome
    entrega.mkdir(parents=True, exist_ok=True)
    for idioma in ("pt", "en"):
        caminho = subjects / f"subject.{idioma}.txt"
        if not caminho.exists():
            caminho.write_text(enunciado(exercicio, idioma), encoding="utf-8")
    if exercicio.anexo:
        nome, conteudo = exercicio.anexo
        for pasta_anexo in (subjects, entrega):
            caminho = pasta_anexo / nome
            if not caminho.exists():
                caminho.write_text(conteudo, encoding="utf-8")
    return subjects, entrega


def guardar_trace(pasta, exercicio, resultado):
    destino = pasta / "traces" / f"{time.time_ns()}-{exercicio.nome}.txt"
    destino.write_text(resultado.texto(), encoding="utf-8")
    return destino
