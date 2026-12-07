"""Distribuição dos exercícios por módulo e por nível de prova."""
from .banco import BANCO as PROPRIOS
from .modulos import BANCO as ESTUDO, EXTRAS_POR_TEMA
from .unificado import DIFICULDADES_UNIFICADAS, MODULOS_UNIFICADOS
from .listas42 import LISTAS_42


BANCO = {**PROPRIOS, **ESTUDO}

def grupos_do_perfil(perfil):
    return tuple(tuple(nomes.split()) for nomes in perfil[3])


def _fatiar(lista, partes):
    tamanho = len(lista)
    return tuple(
        " ".join(lista[(i * tamanho) // partes:((i + 1) * tamanho) // partes])
        for i in range(partes)
    )


_ORDENADOS_TERMINAL = list(DIFICULDADES_UNIFICADAS)
_FACEIS = [n for n in _ORDENADOS_TERMINAL if DIFICULDADES_UNIFICADAS[n] == "easy"]
_MEDIOS = [n for n in _ORDENADOS_TERMINAL if DIFICULDADES_UNIFICADAS[n] == "medium"]
_AVANCADOS = [n for n in _ORDENADOS_TERMINAL if DIFICULDADES_UNIFICADAS[n] == "hard"]

# Faixas do treino tradicional, na ordem em que os níveis aparecem no sorteio.
GRUPOS_TERMINAL = (
    *_fatiar(_FACEIS, 5),
    *_fatiar(_MEDIOS, 4),
    " ".join(_AVANCADOS),
)

PROVA_LOCAL = ("Prova de C", 300, 10)
PROVA_QUANTIDADE = 10
PROVA_EXTRAS = 3
PROVA_FACEIS_MIN = 2
PROVA_POR_DIFICULDADE = {"easy": 3, "medium": 5, "hard": 2}
PROVA_VARIADOS = "variados"
TREINO_LIVRE = ("Treino de C", None, 0, GRUPOS_TERMINAL)


def _recortes_prova():
    extras_disponiveis = set(next(grupo for codigo, _, _, grupo in MODULOS_UNIFICADOS if codigo == "VARIADOS"))
    oficiais = {lista.codigo: lista.ordem for lista in LISTAS_42}
    listas, extras, recortes = {}, [], {}
    for codigo, _, _, grupo in MODULOS_UNIFICADOS:
        if codigo == "VARIADOS":
            continue
        listas.update(dict.fromkeys((*grupo, *oficiais.get(codigo, ()))))
        novos_extras = EXTRAS_POR_TEMA.get(codigo, ())
        if not set(novos_extras) <= extras_disponiveis:
            raise ValueError(f"Desafio extra desconhecido em {codigo}")
        extras.extend(novos_extras)
        recortes[codigo] = (tuple(listas), tuple(extras))
    recortes["all"] = (tuple(listas), tuple(sorted(extras_disponiveis)))
    return recortes


RECORTES_PROVA = _recortes_prova()
