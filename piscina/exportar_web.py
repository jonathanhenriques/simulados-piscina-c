"""Exporta o mesmo catálogo e as mesmas regras para a aplicação estática."""
import json
import sys

from .banco import FORMATOS_DE_TESTE
from .catalogo import BANCO, MODULOS, PERFIS, grupos_do_perfil
from .corretor import LIMITE_BYTES, LIMITE_EXECUCAO, montar_driver
from .preferencias import GUIA, GUIA_MINUTOS, PADRAO, PAUSA_MAXIMA, PAUSAS, SENHA, SENHA_ANTERIOR, USUARIO
from .sessao import enunciado


TEMAS_EN = (
    "Output and loops", "Pointers and values", "Editing strings",
    "Comparing and joining", "Strings and numbers", "Loops and recursion",
    "Command-line arguments", "Memory allocation", "Structures and headers",
    "Separate C compilation", "Input and output", "Function pointers",
    "Linked lists", "Binary trees",
)


def exportar():
    exercicios = {}
    for nome, ex in BANCO.items():
        exercicios[nome] = {
            "name": nome,
            "subject": {idioma: enunciado(ex, idioma) for idioma in ("pt", "en")},
            "files": [ex.arquivo] if ex.arquivo else list(ex.obrigatorios),
            "multiple": ex.varios_arquivos,
            "prototype": ex.prototipo,
            "driver": montar_driver(ex) if ex.prototipo else "",
            "attachment": ex.anexo,
            "allowed": ex.permitidas,
            "format": FORMATOS_DE_TESTE.get(nome),
            "cases": [
                {
                    "args": caso.entrada,
                    "out": caso.saida.decode("utf-8"),
                    "stdin": caso.stdin.decode("utf-8") if caso.stdin is not None else None,
                }
                for caso in ex.casos
            ],
        }
    return {
        "exercises": exercicios,
        "modules": [
            {"id": codigo, "name": {"pt": tema, "en": ingles}, "group": nomes}
            for (codigo, (tema, nomes)), ingles in zip(MODULOS.items(), TEMAS_EN, strict=True)
        ],
        "profiles": [
            {"id": "final" if i == len(PERFIS) - 1 else f"week-{i + 1}",
             "name": nome, "minutes": minutos, "points": pontos, "groups": grupos_do_perfil(perfil)}
            for i, perfil in enumerate(PERFIS) for nome, minutos, pontos, _ in (perfil,)
        ],
        "guide": {"exercises": GUIA, "minutes": GUIA_MINUTOS},
        "account": {"user": USUARIO, "password": SENHA, "previousPassword": SENHA_ANTERIOR},
        "preferences": PADRAO,
        "cooldowns": PAUSAS,
        "maximumCooldown": PAUSA_MAXIMA,
        "limits": {"bytes": LIMITE_BYTES, "seconds": LIMITE_EXECUCAO},
    }


if __name__ == "__main__":
    json.dump(exportar(), sys.stdout, ensure_ascii=False, separators=(",", ":"))
