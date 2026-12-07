"""Listas da Piscine de C, em ordem de entrega.

Referência: https://ilsyabri.github.io/42-1337-piscine-pool-experience-c-shell/
"""

from . import c00, c01, c02, c03, c04, c05, c06, c07, c08

LISTAS_42 = tuple(modulo.lista for modulo in (c00, c01, c02, c03, c04, c05, c06, c07, c08))
TITULOS_42 = {nome: titulo for lista in LISTAS_42 for nome, titulo in lista.titulos.items()}
ENTREGAS_42 = {}
for lista in LISTAS_42:
    for i, nome in enumerate(lista.ordem):
        ENTREGAS_42.setdefault(nome, []).append(f"{lista.codigo}/ex{i:02d}")
