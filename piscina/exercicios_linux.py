"""Catálogo do terminal Linux unificado com os exercícios, módulos (C00–C13) e dificuldades da Web."""
from .catalogo import GRUPOS_TERMINAL
from .unificado import (
    DIFICULDADES_UNIFICADAS, EXERCICIOS_UNIFICADOS, MODULO_DO_EXERCICIO,
    MODULOS_UNIFICADOS, RENOMEADOS, ROTULO_DIFICULDADE,
)

BANCO_LINUX = dict(EXERCICIOS_UNIFICADOS)
NIVEIS = {nome: nivel for nivel, grupo in enumerate(GRUPOS_TERMINAL) for nome in grupo.split()}
ORDEM_PRATICA = {codigo: grupo for codigo, _, _, grupo in MODULOS_UNIFICADOS}
TEMAS = {
    codigo.lower(): (f"{codigo} · {tema_pt}" if codigo != "VARIADOS" else tema_pt, grupo)
    for codigo, tema_pt, _, grupo in MODULOS_UNIFICADOS
}
ALIASES_TEMAS = {
    "fora-das-listas": "variados",
    "fora das listas": "variados",
    "saida": "c00",
    "ponteiros": "c01",
    "strings": "c02",
    "funcoes": "c03",
    "conversao": "c04",
    "matematica": "c05",
    "argumentos": "c06",
    "memoria": "c07",
    "estruturas": "c08",
    "compilacao": "c09",
    "entrada": "c10",
    "callbacks": "c11",
    "listas": "c12",
    "arvores": "c13",
}
DIFICULDADES_LINUX = {
    nome: ROTULO_DIFICULDADE[nivel]
    for nome, nivel in DIFICULDADES_UNIFICADAS.items()
}
DICAS = {}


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
    return None
