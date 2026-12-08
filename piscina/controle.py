"""Gera a lista de controle a partir dos exercícios disponíveis."""
import argparse
from pathlib import Path

from .catalogo import PROVA_POR_DIFICULDADE, RECORTES_PROVA, TREINO_LIVRE, grupos_do_perfil
from .exercicios_linux import BANCO_LINUX, DIFICULDADES_LINUX, MODULO_DO_EXERCICIO
from .titulos import nome_exibido
from .provas42 import NIVEIS_EXAME, rotulo_nivel
from .modelos import fundamentos
from .listas42 import LISTAS_42
from .unificado import MODELOS, MODULOS_UNIFICADOS

GRUPOS_CATALOGO = (
    *MODULOS_UNIFICADOS,
    *((codigo, f"Modelo lista {codigo}", "", grupo) for codigo, grupo in MODELOS),
    *((lista.codigo, f"42 · {lista.codigo}", "", lista.ordem) for lista in LISTAS_42),
    *((nivel, f"Exame · {rotulo_nivel(nivel)}", "", grupo) for nivel, grupo in NIVEIS_EXAME.items()),
    ("FUNDAMENTOS", "Fundamentos", "", fundamentos.exercicios),
)


def documento():
    linhas = [
        "# Exercícios do Mergulho C", "", "O navegador e o Linux usam este catálogo.", "",
        "| Tema | Exercício | Identificador | Tipo | Casos |", "| --- | --- | --- | --- | ---: |",
    ]
    for _, titulo, _, grupo in GRUPOS_CATALOGO:
        for numero, nome in enumerate(grupo):
            ex = BANCO_LINUX[nome]
            arquivos = ex.obrigatorios or (ex.arquivo,)
            tipo = "Função" if ex.prototipo else "Cabeçalho" if all(a.endswith(".h") for a in arquivos) else "Programa"
            exibicao = f"{titulo}/ex{numero:02d}" if titulo.startswith("42 · ") else titulo
            linhas.append(f"| {exibicao} | {nome_exibido(nome)} | `{nome}` | {tipo} | {len(ex.casos)} |")
    return "\n".join(linhas) + "\n"


def documento_linux():
    recorte_minimo = {}
    for codigo, (listas, extras) in RECORTES_PROVA.items():
        for nome in (*listas, *extras):
            recorte_minimo.setdefault(nome, ("Catálogo completo" if codigo == "all" else str(int(codigo[1:]))))
    niveis_treino = {
        nome: nivel for nivel, nomes in enumerate(grupos_do_perfil(TREINO_LIVRE)) for nome in nomes
    }
    distribuicao = ", ".join(
        f"{PROVA_POR_DIFICULDADE[nivel]} {rotulo}"
        for nivel, rotulo in (("easy", "fáceis"), ("medium", "médios"), ("hard", "difíceis"))
    )
    linhas = [
        "# Controle dos exercícios no Linux",
        "",
        f"**{len(BANCO_LINUX)} exercícios**, todos com solução e disponíveis também no navegador.",
        "",
        "Use `exameshell --listar-exame` para consultar os níveis e `exameshell --nivel-exame 2` para praticar um deles. "
        "Para abrir diretamente um exercício, use seu nome, como em `exameshell --treino count_words`.",
        "",
        f"O exame do menu segue esta ordem de dificuldade ({distribuicao}). "
        "Os recortes da linha de comando continuam disponíveis com `--exame TEMA`. "
        "O treino tradicional sorteia cinco fáceis, quatro médios e um difícil.",
        "",
        "| Exercício | Identificador | Tipo | Módulo | Dificuldade | Nível no treino livre | Primeiro recorte no exame |",
        "| --- | --- | --- | --- | --- | ---: | --- |",
    ]
    for codigo, titulo, _, grupo in GRUPOS_CATALOGO:
        for nome in grupo:
            exercicio = BANCO_LINUX[nome]
            arquivos = (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios
            somente_h = exercicio.varios_arquivos and not exercicio.prototipo and all(a.endswith(".h") for a in arquivos)
            tipo = "Função" if exercicio.prototipo else ("Cabeçalho" if somente_h else "Programa")
            dificuldade = DIFICULDADES_LINUX[nome]
            linhas.append(
                f"| {nome_exibido(nome)} | `{nome}` | {tipo} | {titulo if titulo.startswith("Exame ·") else MODULO_DO_EXERCICIO.get(nome, codigo)} | "
                f"{dificuldade} | {niveis_treino.get(nome, '—')} | {recorte_minimo.get(nome, 'Catálogo completo')} |"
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
