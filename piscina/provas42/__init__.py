"""Contratos públicos de exames da Piscine e relatos adicionais."""
from dataclasses import replace

from ..banco import caso
from . import avancados, final, funcoes, iniciais, intermediarios
from .base import VARIANTES, adaptar

NIVEIS_EXAME = {
    "0": ("aff_a", "aff_first_param", "aff_last_param", "aff_z", "ft_countdown", "ft_print_numbers",
          "hello", "maff_alpha", "maff_revalpha", "only_a", "only_z"),
    "1": ("first_word", "fizzbuzz", "ft_putstr", "ft_strcpy", "ft_strlen", "ft_swap",
          "repeat_alpha", "rev_print", "rot_13", "rotone", "search_and_replace", "ulstr"),
    "2": ("alpha_mirror", "do_op", "ft_atoi_exam", "ft_strcmp", "ft_strdup", "ft_strrev", "inter",
          "is_power_of_2", "last_word", "max", "print_bits", "reverse_bits", "swap_bits", "union", "wdmatch"),
    "3": ("add_prime_sum", "epur_str", "expand_str", "ft_atoi_base_exam", "ft_list_size", "ft_range_exam",
          "ft_rrange", "hidenp", "lcm", "paramsum", "pgcd", "print_hex", "rstr_capitalizer", "str_capitalizer", "tab_mult"),
    "4": ("brainfuck", "check_mate", "flood_fill", "fprime", "ft_itoa", "ft_itoa_base", "ft_list_foreach",
          "ft_list_remove_if", "ft_split_exam", "moment", "rev_wstr", "rostring", "sort_int_tab", "sort_list"),
    "5": ("biggest_pal", "brackets", "cycle_detector", "options", "print_memory", "rpn_calc"),
    "relatos": ("count_alpha", "count_island", "count_words", "infin_add", "infin_mult", "ord_alphlong"),
}

EXAME_POR_EXERCICIO = {nome: nivel for nivel, nomes in NIVEIS_EXAME.items() for nome in nomes}
SOLUCOES_REAPROVEITADAS = {
    "aff_first_param": "show_first_argument",
    "aff_last_param": "show_last_argument",
    "ft_countdown": "decimal_countdown",
    "first_word": "print_first_word",
    "repeat_alpha": "repeat_letters",
    "ft_atoi_exam": "parse_ascii_decimal",
    "ft_strrev": "reverse_text",
    "inter": "intersect_characters",
    "is_power_of_2": "is_power_of_two",
    "last_word": "show_last_word",
    "reverse_bits": "reverse_byte_bits",
    "swap_bits": "exchange_byte_halves",
    "union": "union_characters",
    "wdmatch": "match_subsequence",
    "epur_str": "normalize_word_spaces",
    "expand_str": "expand_word_spacing",
    "ft_itoa": "format_decimal",
    "rev_wstr": "reverse_word_order",
    "rostring": "rotate_first_word",
}
COLECOES_EXAME = tuple(modulo.prova for modulo in (iniciais, intermediarios, funcoes, avancados, final))
APELIDOS_EXAME = {"checkmate": "check_mate", "chessmate": "check_mate"}
NOMES_EXAME = {nome: VARIANTES.get(nome, nome) for nome in EXAME_POR_EXERCICIO}


def rotulo_nivel(nivel, idioma="pt"):
    if nivel == "relatos":
        return "Relatos sem nível confirmado" if idioma == "pt" else "Reports with no confirmed level"
    return f"Nível {nivel}" if idioma == "pt" else f"Level {nivel}"


def rotulo_estilo_exame(nivel, idioma="pt"):
    rotulo = "Estilo de exame" if idioma == "pt" else "Exam style"
    return f"{rotulo} · {rotulo_nivel(nivel, idioma)}"



def integrar_exames(exercicios, solucoes, dificuldades, modulos):
    novos = {}
    for prova in COLECOES_EXAME:
        for nome, exercicio in prova.exercicios.items():
            if nome in exercicios or nome in novos:
                raise ValueError(f"Exercício de exame duplicado: {nome}")
            novos[nome] = (exercicio, prova.solucoes[nome])
    for nome, origem in SOLUCOES_REAPROVEITADAS.items():
        permitidas = ("write", "malloc", "free") if nome in ("rev_wstr", "rostring") else None
        novos[nome] = adaptar(nome, origem, exercicios, solucoes, permitidas=permitidas)

    # O exercício de prova usa três separadores e recebe apenas uma cadeia.
    ex = exercicios["ft_split"]
    gabarito = solucoes["ft_split"]["ft_split.c"].replace(
        "char **ft_split(char *str, char *charset)\n{",
        'char **ft_split(char *str)\n{\n    char *charset = " \\t\\n";', 1)
    testes = tuple(replace(c, entrada=(c.entrada[0],)) for c in ex.casos if c.entrada[1] == " ")
    variante = replace(ex, nome="ft_split_exam", arquivo_entrega="ft_split.c",
        pt="Separe a cadeia em palavras delimitadas por espaços, tabs e quebras de linha. Aloque as palavras e um vetor terminado por NULL. O teste mostra cada palavra entre colchetes.",
        en="Split the string at spaces, tabs and newlines. Allocate each word and a NULL-terminated array. The grader shows each word in brackets.",
        prototipo="char **ft_split(char *str)", corpo_teste=ex.corpo_teste.replace("ft_split(argv[1], argv[2])","ft_split(argv[1])"),
        casos=(caso((" a\tb\nc ",),"[a][b][c]"), caso(("",),""), caso((" \t\n",),""), *testes))
    novos[variante.nome] = (variante, {"ft_split.c":gabarito})

    ex, ref = novos["rostring"]
    novos["rostring"] = (
        replace(ex, pt=ex.pt.replace("Com outra quantidade de argumentos, escreva só a quebra.","Use o primeiro argumento e ignore os demais. Sem argumentos, escreva só a quebra."),
            en="Rotate the first argument one word left. Spaces and tabs delimit words. Print one space between words and a final newline. Ignore extra arguments.",
            casos=tuple(c for c in ex.casos if len(c.entrada)<=1) + (caso(("a b","ignored"),"b a\n"),)),
        {"rostring.c":ref["rostring.c"].replace("argc == 2","argc >= 2")})

    if set(novos) - EXAME_POR_EXERCICIO.keys():
        raise ValueError(f"Exercícios sem nível: {set(novos) - EXAME_POR_EXERCICIO.keys()}")
    for nome, nivel in EXAME_POR_EXERCICIO.items():
        if nome in novos:
            exercicios[nome], solucoes[nome] = novos[nome]
            dificuldades[nome] = "easy" if nivel in ("0","1") else "medium" if nivel in ("2","3") else "hard"
            modulos[nome] = rotulo_estilo_exame(nivel)
        elif nome not in exercicios:
            raise ValueError(f"Exercício de exame ausente: {nome}")
