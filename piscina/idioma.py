"""Idioma de apresentação do simulador de terminal."""
from contextvars import ContextVar


idioma = ContextVar("idioma", default="pt")


def tr(portugues, ingles):
    return ingles if idioma.get() == "en" else portugues
