"""Arquivos de referência para os exercícios do terminal."""
from pathlib import Path

from .unificado import SOLUCOES_UNIFICADAS


PASTA_FONTES = Path(__file__).with_name("solucoes_linux")


def arquivos_esperados(exercicio):
    return (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios


def obter_solucao(exercicio):
    if exercicio.nome in SOLUCOES_UNIFICADAS:
        return SOLUCOES_UNIFICADAS[exercicio.nome]
    arquivos = arquivos_esperados(exercicio)
    if all((PASTA_FONTES / nome).is_file() for nome in arquivos):
        return {nome: (PASTA_FONTES / nome).read_text(encoding="utf-8") for nome in arquivos}
    return None


def tem_solucao(exercicio):
    return obter_solucao(exercicio) is not None


def copiar_solucao(pasta, exercicio):
    fontes = obter_solucao(exercicio)
    if fontes is None:
        return None
    destino = pasta / "solucoes" / exercicio.nome
    destino.mkdir(parents=True, exist_ok=True)
    arquivos = arquivos_esperados(exercicio)
    for nome in arquivos:
        caminho = destino / nome
        if not caminho.exists():
            caminho.write_text(fontes[nome], encoding="utf-8")
    return destino / arquivos[0]
