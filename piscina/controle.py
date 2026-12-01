"""Gera a lista de controle a partir dos exercícios disponíveis."""
import argparse
from collections import defaultdict
from pathlib import Path

from .catalogo import BANCO, ESTUDO, EXAMES, MODULOS, PERFIS, grupos_do_perfil


def documento():
    locais = defaultdict(list)
    for codigo, (_, nomes) in MODULOS.items():
        for nome in nomes:
            locais[nome].append(f"{codigo} (módulo)")
    for perfil in PERFIS:
        niveis = defaultdict(list)
        for numero, nomes in enumerate(grupos_do_perfil(perfil), 1):
            for nome in nomes:
                niveis[nome].append(str(numero))
        for nome, numeros in niveis.items():
            locais[nome].append(f"{perfil[0]} N{', N'.join(numeros)}")

    linhas = [
        "# Controle dos exercícios",
        "",
        "Lista gerada por `make catalogo` a partir do banco do simulador.",
        "",
        f"**{len(BANCO)} exercícios distintos** · {len(ESTUDO)} nos módulos · {len(EXAMES)} nos exames",
        "",
        "Os modos podem compartilhar exercícios. As colunas de módulo e prova mostram todas as ocorrências.",
        "",
        "| Exercício | Módulo ou prova | Tipo | Enunciado | Casos |",
        "| --- | --- | --- | --- | ---: |",
    ]
    for nome, ex in sorted(BANCO.items()):
        tipo = "Função" if ex.prototipo else "Programa"
        idiomas = " / ".join(idioma for idioma, tem in (("PT", ex.pt), ("EN", ex.en)) if tem)
        linhas.append(f"| `{nome}` | {' · '.join(locais[nome])} | {tipo} | {idiomas} | {len(ex.casos)} |")
    return "\n".join(linhas) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    arquivo = Path(__file__).resolve().parents[1] / "EXERCICIOS.md"
    texto = documento()
    if args.check:
        if not arquivo.is_file() or arquivo.read_text(encoding="utf-8") != texto:
            parser.exit(1, "EXERCICIOS.md desatualizado. Rode make catalogo.\n")
    else:
        arquivo.write_text(texto, encoding="utf-8")


if __name__ == "__main__":
    main()
