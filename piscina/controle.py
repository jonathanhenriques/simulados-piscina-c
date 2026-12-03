"""Gera a lista de controle a partir dos exercícios disponíveis."""
import argparse
from collections import defaultdict
from pathlib import Path

from .catalogo import BANCO, ESTUDO, EXAMES, MODULOS, PERFIS, RECORTES_PROVA, TREINO_LIVRE, grupos_do_perfil
from .exercicios_linux import BANCO_LINUX, DIFICULDADES_LINUX, MODULO_DO_EXERCICIO
from .unificado import MODULOS_UNIFICADOS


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


def documento_linux():
    recorte_minimo = {}
    for codigo, (listas, extras) in RECORTES_PROVA.items():
        for nome in (*listas, *extras):
            recorte_minimo.setdefault(nome, codigo if codigo != "all" else "Catálogo completo")
    niveis_treino = {
        nome: nivel for nivel, nomes in enumerate(grupos_do_perfil(TREINO_LIVRE)) for nome in nomes
    }
    linhas = [
        "# Controle dos exercícios no Linux",
        "",
        f"**{len(BANCO_LINUX)} exercícios**, todos com solução e alinhados ao catálogo Web (`C00`–`C13`).",
        "",
        "Para abrir um exercício ou módulo diretamente, use `exameshell --treino` seguido do nome ou módulo "
        "(ex.: `exameshell --treino ft_putchar`, `exameshell --treino C02 --dificuldade facil`).",
        "",
        "O exame sorteia dez exercícios em dificuldade crescente, começando com pelo menos dois fáceis. "
        "A opção 14 sorteia apenas exercícios do tema Fora das listas. "
        "As outras opções incluem três desafios extras compatíveis com o recorte escolhido. "
        "O treino tradicional sorteia cinco fáceis, quatro médios e um avançado. "
        "Os módulos seguem a ordem dos PDFs de referência.",
        "",
        "| Exercício | Tipo | Módulo | Dificuldade | Nível no treino livre | Primeiro recorte no exame |",
        "| --- | --- | --- | --- | ---: | --- |",
    ]
    for codigo, _, _, grupo in MODULOS_UNIFICADOS:
        for nome in grupo:
            exercicio = BANCO_LINUX[nome]
            arquivos = (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios
            somente_h = exercicio.varios_arquivos and not exercicio.prototipo and all(a.endswith(".h") for a in arquivos)
            tipo = "Função" if exercicio.prototipo else ("Cabeçalho" if somente_h else "Programa")
            dificuldade = DIFICULDADES_LINUX[nome]
            linhas.append(
                f"| `{exercicio.nome}` | {tipo} | {MODULO_DO_EXERCICIO.get(nome, codigo)} | "
                f"{dificuldade} | {niveis_treino.get(nome, '—')} | {recorte_minimo.get(nome, '—')} |"
            )
    return "\n".join(linhas) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raiz = Path(__file__).resolve().parents[1]
    for caminho, gerar in (("EXERCICIOS.md", documento), ("docs/EXERCICIOS-LINUX.md", documento_linux)):
        arquivo = raiz / caminho
        texto = gerar()
        if args.check:
            if not arquivo.is_file() or arquivo.read_text(encoding="utf-8") != texto:
                parser.exit(1, f"{caminho} desatualizado. Rode make catalogo.\n")
        else:
            arquivo.write_text(texto, encoding="utf-8")


if __name__ == "__main__":
    main()
