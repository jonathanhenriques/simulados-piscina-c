"""Exporta o catálogo e os recortes de conteúdo para a aplicação estática."""
import json
import sys

from .catalogo import PROVA_LOCAL, PROVA_POR_DIFICULDADE, PROVA_QUANTIDADE
from .listas42 import LISTAS_42
from .provas42 import APELIDOS_EXAME, NIVEIS_EXAME, EXAME_POR_EXERCICIO, rotulo_nivel
from .corretor import LIMITE_BYTES, LIMITE_EXECUCAO, montar_driver
from .dicas import dicas_para
from .percursos import ASSUNTOS, CONTEXTOS
from .preferencias import GUIA
from .titulos import nome_exibido, titulo_exercicio
from .unificado import (
    DIFICULDADES_UNIFICADAS, EXERCICIOS_UNIFICADOS, FORMATOS_UNIFICADOS,
    MODULOS_UNIFICADOS, NOMES_INGLES, RENOMEADOS, SOLUCOES_UNIFICADAS,
    formatar_subject,
)


def exportar():
    exercicios = {}
    for nome, ex in EXERCICIOS_UNIFICADOS.items():
        arquivos = [ex.arquivo] if ex.arquivo else list(ex.obrigatorios)
        referencias = SOLUCOES_UNIFICADAS.get(nome)
        exercicios[nome] = {
            "name": nome,
            "title": {idioma: nome_exibido(nome) for idioma in ("pt", "en")},
            "previousTitle": titulo_exercicio(nome),
            "examLevel": EXAME_POR_EXERCICIO.get(nome),
            "difficulty": DIFICULDADES_UNIFICADAS[nome],
            "subject": {
                idioma: formatar_subject(ex, idioma, no_terminal=False)
                for idioma in ("pt", "en")
            },
            "practiceSubject": {
                idioma: formatar_subject(ex, idioma, treino=True)
                for idioma in ("pt", "en")
            },
            "hints": {idioma: dicas_para(ex, idioma) for idioma in ("pt", "en")},
            "files": arquivos,
            "multiple": ex.varios_arquivos,
            "argv0": ex.argv0,
            "normalization": ex.normalizacao,
            "prototype": ex.prototipo,
            "driver": (
                montar_driver(ex) if ex.prototipo
                else (ex.corpo_teste if ex.varios_arquivos and ex.corpo_teste else "")
            ),
            "attachment": ex.anexo,
            "allowed": ex.permitidas,
            "format": FORMATOS_UNIFICADOS.get(nome),
            "fixtureFiles": any(caso.arquivos for caso in ex.casos),
            "cases": [
                {
                    "args": caso.entrada,
                    "files": dict(caso.arquivos),
                    "argv0": caso.argv0,
                    "out": caso.saida.decode("utf-8"),
                    "stdin": caso.stdin.decode("utf-8") if caso.stdin is not None else None,
                }
                for caso in ex.casos
            ],
        }
        if referencias:
            exercicios[nome]["solution"] = referencias
    modelos_ate = {}
    recortes = []
    oficiais = {lista.codigo: lista.ordem for lista in LISTAS_42}
    for codigo, _, _, grupo in CONTEXTOS:
        modelos_ate.update(dict.fromkeys((*grupo, *oficiais.get(codigo, ()))))
        recortes.append({"id": codigo, "lists": list(modelos_ate)})
    return {
        "exercises": exercicios,
        "exam": {
            "minutes": PROVA_LOCAL[1],
            "count": PROVA_QUANTIDADE,
            "points": PROVA_LOCAL[2],
            "distribution": PROVA_POR_DIFICULDADE,
            "scopes": recortes,
        },
        "modules": [
            {"id": codigo, "name": {"pt": tema_pt, "en": tema_en}, "group": list(grupo)}
            for codigo, tema_pt, tema_en, grupo in sorted(
                MODULOS_UNIFICADOS, key=lambda modulo: modulo[0] != "VARIADOS"
            )
        ],
        "contexts": [
            {"id": f"context-{codigo}", "name": {"pt": pt, "en": en}, "group": grupo}
            for codigo, pt, en, grupo in CONTEXTOS
        ],
        "examLevels": [
            {"id": f"exam-{nivel}", "name": {idioma: rotulo_nivel(nivel, idioma) for idioma in ("pt", "en")}, "group": grupo}
            for nivel, grupo in NIVEIS_EXAME.items()
        ],
        "officialLists": [
            {"id": f"official-{lista.codigo}", "name": {"pt": lista.codigo, "en": lista.codigo}, "group": lista.ordem}
            for lista in LISTAS_42
        ],
        "topics": [
            {"id": codigo, "name": {"pt": pt, "en": en}, "group": grupo}
            for codigo, pt, en, grupo in ASSUNTOS
        ],
        "introductory": [NOMES_INGLES.get(n, n) for n in GUIA],
        "renamedExercises": RENOMEADOS,
        "examAliases": APELIDOS_EXAME,
        "limits": {"bytes": LIMITE_BYTES, "seconds": LIMITE_EXECUCAO},
    }


if __name__ == "__main__":
    json.dump(exportar(), sys.stdout, ensure_ascii=False, separators=(",", ":"))
