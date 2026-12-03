"""Catálogo do terminal Linux, com os mesmos temas e dificuldades da Web."""
from unicodedata import combining, normalize

from .catalogo import GRUPOS_TERMINAL
from .titulos import TITULOS_PT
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


EXERCICIOS_POR_TITULO = {
    normalizar_titulo(titulo): nome for nome, titulo in TITULOS_PT.items()
}


def resolver_exercicio_linux(chave):
    if not chave:
        return None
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
