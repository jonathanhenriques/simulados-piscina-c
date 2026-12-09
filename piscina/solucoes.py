"""Arquivos de referência para os exercícios do terminal."""
from .unificado import SOLUCOES_UNIFICADAS
from .variacoes import VARIACOES_POR_ID


def arquivos_esperados(exercicio):
    return (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios


def obter_solucao(exercicio):
    if exercicio.nome in VARIACOES_POR_ID:
        return VARIACOES_POR_ID[exercicio.nome].solucoes
    return SOLUCOES_UNIFICADAS.get(exercicio.nome)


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
