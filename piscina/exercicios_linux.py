"""Catálogo do terminal Linux, com os mesmos temas e dificuldades da Web."""
from unicodedata import combining, normalize

from .catalogo import GRUPOS_TERMINAL
from .percursos import ASSUNTOS, CONTEXTOS
from .titulos import TITULOS_MODELOS, TITULOS_PT, nome_exibido
from .listas42 import LISTAS_42, TITULOS_42
from .provas42 import APELIDOS_EXAME
from .unificado import (
    DIFICULDADES_UNIFICADAS, EXERCICIOS_UNIFICADOS, MODULO_DO_EXERCICIO,
    MODULOS_UNIFICADOS, RENOMEADOS, ROTULO_DIFICULDADE,
)

BANCO_LINUX = dict(EXERCICIOS_UNIFICADOS)
NIVEIS = {nome: nivel for nivel, grupo in enumerate(GRUPOS_TERMINAL) for nome in grupo.split()}
ORDEM_PRATICA = {codigo: grupo for codigo, _, _, grupo in MODULOS_UNIFICADOS}
TEMAS = {
    codigo.lower(): (tema_pt, grupo)
    for codigo, tema_pt, _, grupo in MODULOS_UNIFICADOS
}
CONTEXTOS_TREINO = {
    codigo: (titulo, grupo) for codigo, titulo, _, grupo in CONTEXTOS
}
LISTAS_42_TREINO = {lista.codigo: (lista.codigo, tuple(lista.ordem)) for lista in LISTAS_42}
ASSUNTOS_TREINO = {
    codigo: (titulo, grupo) for codigo, titulo, _, grupo in ASSUNTOS
}
ALIASES_TEMAS = {
    "fora-dos-temas": "variados",
    "fora dos temas": "variados",
    "fora-das-listas": "variados",
    "fora das listas": "variados",
    "saida": "c00",
    "ponteiros": "c04",
    "strings": "c01",
    "funcoes": "c12",
    "conversao": "c03",
    "matematica": "c07",
    "argumentos": "c02",
    "memoria": "c10",
    "estruturas": "c11",
    "compilacao": "c11",
    "entrada": "c09",
    "callbacks": "c12",
    "listas": "c13",
    "arvores": "c13",
}
DIFICULDADES_LINUX = {
    nome: ROTULO_DIFICULDADE[nivel]
    for nome, nivel in DIFICULDADES_UNIFICADAS.items()
}

def normalizar_titulo(texto):
    sem_acentos = "".join(c for c in normalize("NFD", texto.casefold()) if not combining(c))
    return " ".join(sem_acentos.split())


def resolver_assunto(chave):
    chave = normalizar_titulo(chave)
    if chave in ASSUNTOS_TREINO:
        return chave
    return next((codigo for codigo, (titulo, _) in ASSUNTOS_TREINO.items()
                 if normalizar_titulo(titulo) == chave), None)


def filtrar_treino(contexto=None, assunto=None, dificuldade=None):
    titulo, candidatos = CONTEXTOS_TREINO[contexto] if contexto else ("", NIVEIS)
    if assunto:
        rotulo, grupo = ASSUNTOS_TREINO[assunto]
        titulo = f"{titulo} · {rotulo}" if titulo else rotulo
        candidatos = [nome for nome in candidatos if nome in grupo]
    if dificuldade:
        rotulo = ROTULO_DIFICULDADE[dificuldade]
        titulo = f"{titulo} · {rotulo}" if titulo else rotulo
        candidatos = [nome for nome in candidatos if DIFICULDADES_UNIFICADAS[nome] == dificuldade]
    return f"Treino · {titulo}" if titulo else "Treino", list(candidatos)


EXERCICIOS_POR_TITULO = {
    normalizar_titulo(titulo): nome for titulos in (TITULOS_PT, TITULOS_MODELOS, TITULOS_42) for nome, titulo in titulos.items()
}


EXERCICIOS_POR_TITULO.update({normalizar_titulo(nome_exibido(nome)): nome for nome in BANCO_LINUX})


def resolver_exercicio_linux(chave):
    if not chave:
        return None
    chave = chave.strip().lower()
    chave = APELIDOS_EXAME.get(chave.removesuffix(".c"), chave.removesuffix(".c"))
    if chave in BANCO_LINUX:
        return chave
    if chave in RENOMEADOS and RENOMEADOS[chave] in BANCO_LINUX:
        return RENOMEADOS[chave]
    sem_ft = chave.removeprefix("ft_")
    if sem_ft in BANCO_LINUX:
        return sem_ft
    if sem_ft in RENOMEADOS and RENOMEADOS[sem_ft] in BANCO_LINUX:
        return RENOMEADOS[sem_ft]
    return EXERCICIOS_POR_TITULO.get(normalizar_titulo(chave))
