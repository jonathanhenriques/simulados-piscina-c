"""Exporta o catálogo e os recortes de conteúdo para a aplicação estática."""
import json
import sys

from .catalogo import PROVA_LOCAL
from .corretor import LIMITE_BYTES, LIMITE_EXECUCAO, montar_driver
from .desafios_web import COBERTURA
from .preferencias import GUIA
from .unificado import (
    DIFICULDADES_UNIFICADAS, EXERCICIOS_UNIFICADOS, FORMATOS_UNIFICADOS,
    MODULOS_UNIFICADOS, NOMES_INGLES, RENOMEADOS, SOLUCOES_UNIFICADAS,
    formatar_subject,
)

# Lista mínima cujo conteúdo permite resolver cada desafio de Variados.
EXTRAS_POR_LISTA = {
    "C00": "wave_line three_line_bars ft_countdown maff_alpha hello only_z fizzbuzz",
    "C01": "clamp_value rotate_three max second_distinct shift_array_left max_window_sum reduce_fraction",
    "C02": (
        "swap_extremes largest_block count_words count_case_switches index_after compress_neighbors "
        "strip_hyphens mask_digits last_digit ft_strrepl ft_strrev balance_parentheses"
    ),
    "C03": "common_prefix ft_strcspn ft_strspn ft_strpbrk",
    "C04": "sum_digits sum_up_to_limit common_bits swap_equal_nibbles reverse_bits swap_bits print_bits",
    "C05": "add_prime_sum lcm pgcd is_power_of_2 stair_paths",
    "C06": (
        "short_label between_uppercase two_borders read_even_positions split_commas sign_ranges "
        "interleave_strings count_matching_signs repeat_marks arg_initials arg_separators aff_a "
        "aff_last_param first_word rev_print ulstr aff_first_param alpha_mirror rot13 rotone "
        "camel_to_snake snake_to_camel epur_str expand_str last_word repeat_alpha biggest_pal "
        "count_alpha str_capitalizer rstr_capitalizer rev_wstr rostring ord_alphlong hidenp "
        "wdmatch inter union brackets paramsum fprime do_op tab_mult print_hex aff_z search_and_replace"
    ),
    "C07": "copy_without_digits ft_itoa ft_itoa_base ft_rrange moment str_maxlenoc infin_add infin_mult",
    "C08": "point_quadrant move_point flood_fill brainfuck rpn_calc",
    "C10": "count_island",
}


def recortes_prova():
    extras_disponiveis = set(next(grupo for codigo, _, _, grupo in MODULOS_UNIFICADOS if codigo == "VARIADOS"))
    listas, extras, recortes = [], [], []
    for codigo, _, _, grupo in MODULOS_UNIFICADOS:
        if codigo == "VARIADOS":
            continue
        listas.extend(grupo)
        novos_extras = EXTRAS_POR_LISTA.get(codigo, "").split()
        if not set(novos_extras) <= extras_disponiveis:
            raise ValueError(f"Desafio extra desconhecido em {codigo}")
        extras.extend(novos_extras)
        recortes.append({"id": codigo, "lists": list(listas), "extras": list(extras)})
    recortes.append({"id": "all", "lists": listas, "extras": sorted(extras_disponiveis)})
    return recortes


def exportar():
    exercicios = {}
    for nome, ex in EXERCICIOS_UNIFICADOS.items():
        arquivos = [ex.arquivo] if ex.arquivo else list(ex.obrigatorios)
        referencias = SOLUCOES_UNIFICADAS.get(nome)
        exercicios[nome] = {
            "name": nome,
            "difficulty": DIFICULDADES_UNIFICADAS[nome],
            "subject": {
                idioma: formatar_subject(ex, idioma, no_terminal=False)
                for idioma in ("pt", "en")
            },
            "files": arquivos,
            "multiple": ex.varios_arquivos,
            "prototype": ex.prototipo,
            "driver": (
                montar_driver(ex) if ex.prototipo
                else (ex.corpo_teste if ex.varios_arquivos and ex.corpo_teste else "")
            ),
            "attachment": ex.anexo,
            "allowed": ex.permitidas,
            "format": FORMATOS_UNIFICADOS.get(nome),
            "cases": [
                {
                    "args": caso.entrada,
                    "out": caso.saida.decode("utf-8"),
                    "stdin": caso.stdin.decode("utf-8") if caso.stdin is not None else None,
                }
                for caso in ex.casos
            ],
        }
        if referencias:
            exercicios[nome]["solution"] = referencias
    return {
        "exercises": exercicios,
        "exam": {
            "minutes": PROVA_LOCAL[1],
            "count": 10,
            "extraCount": 3,
            "scopes": recortes_prova(),
        },
        "modules": [
            {"id": codigo, "name": {"pt": tema_pt, "en": tema_en}, "group": list(grupo)}
            for codigo, tema_pt, tema_en, grupo in MODULOS_UNIFICADOS
        ],
        "introductory": [NOMES_INGLES.get(n, n) for n in GUIA],
        "renamedExercises": RENOMEADOS,
        "referenceCoverage": {ref: NOMES_INGLES.get(atual, atual) for ref, atual in COBERTURA.items()},
        "limits": {"bytes": LIMITE_BYTES, "seconds": LIMITE_EXECUCAO},
    }


if __name__ == "__main__":
    json.dump(exportar(), sys.stdout, ensure_ascii=False, separators=(",", ":"))
