"""Modelos de listas C00 a C08."""
from . import c00, c01, c02, c03, c04, c05, c06, c07, c08
from .fundamentos import fundamentos

LISTAS = tuple(modulo.lista for modulo in (c00, c01, c02, c03, c04, c05, c06, c07, c08))
COLECOES = (*LISTAS, fundamentos)
