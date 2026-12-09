"""Exercícios complementares do treino, com entregas independentes."""

import re
from dataclasses import dataclass, replace

from .banco import Caso, Exercicio, funcao, programa
from .dicas import paginas_de_dicas
from .titulos import nome_exibido
from .unificado import (
    DIFICULDADES_UNIFICADAS, EXERCICIOS_UNIFICADOS, FORMATOS_UNIFICADOS,
    MODELOS, SOLUCOES_UNIFICADAS,
)

# Cada linha indica a prática complementar e os exercícios que a antecedem.
# Os modelos C00–C08 já têm pares definidos na própria lista.
PARES = """
short_label read_even_positions longest_label
read_even_positions short_label two_borders
between_uppercase count_case_switches
two_borders arg_initials reverse_arg_endings
arg_initials first_argument_letter
count_case_switches between_uppercase compare_digit_counts
three_line_bars wave_line beacon_line
wave_line three_line_bars hello
print_double_band draw_meter print_gate
draw_meter print_double_band print_signal_panel repeat_marks
draw_bridge mark_spacing seat_map_row
mark_spacing draw_bridge draw_waypoints
draw_hollow_corner draw_stairs
draw_stairs draw_hollow_corner
print_tally lamp_cycle
lamp_cycle print_tally
print_locker_labels countdown_marks
countdown_marks print_locker_labels
show_decimal_digits decimal_countdown ft_countdown
decimal_countdown show_decimal_digits ft_print_numbers
alternate_alphabet_case maff_alpha maff_revalpha
maff_revalpha alternate_alphabet_case
draw_waypoints
print_gate
print_literal_a only_a only_z aff_z
find_letter print_literal_a aff_a spot_marker
aff_a find_letter
ft_putchar
print_pair ft_putchar
show_bracketed_integer ft_putnbr
show_letter_groups ft_print_combn
show_decreasing_triplets ft_print_comb
show_gap_pairs ft_print_comb2
show_reverse_alphabet ft_print_alphabet
show_alphabet ft_print_reverse_alphabet
show_zero_sign ft_is_negative
count_matching_signs sign_ranges
sign_ranges count_matching_signs route_arg_flags
split_commas arg_separators
arg_separators split_commas
copy_without_digits strip_hyphens
strip_hyphens copy_without_digits
trim_tag_edges cut_single_hash
cut_single_hash trim_tag_edges
mask_bracket_digits mask_digits
mask_digits mask_bracket_digits
compress_neighbors largest_block compact_zero_tail
largest_block compress_neighbors rising_run_length
compact_zero_tail group_digits_first
group_digits_first copy_even_tokens
copy_even_tokens even_range
match_brackets balance_parentheses brackets
balance_parentheses match_brackets
replace_characters search_and_replace
search_and_replace replace_characters
rotate_letters rot_13 rotone
rotone rotate_letters
alphabet_mirror alpha_mirror
alpha_mirror alphabet_mirror
invert_letter_case ulstr
ulstr invert_letter_case
is_text_palindrome is_decimal_palindrome biggest_pal
is_decimal_palindrome is_text_palindrome
reverse_copy reverse_text rev_print ft_strrev
copy_after_slash index_after
index_after copy_after_slash
common_prefix shared_tail_length
shared_tail_length common_prefix
find_last_text_piece find_path_segment ft_strstr
find_path_segment
join_within_capacity join_route_parts
join_route_parts join_within_capacity
capitalize_dash_words capitalize_route
str_capitalizer rstr_capitalizer ft_strcapitalize
rstr_capitalizer str_capitalizer
last_digit read_badge_suffix
read_badge_suffix last_digit read_lamp_code
ticket_minutes
split_seconds ticket_minutes
read_signed_decimal ft_atoi
ft_atoi_base ft_atoi_base_exam
read_with_alphabet ft_atoi_base
write_with_alphabet ft_putnbr_base
read_decimal_after_tabs ft_atoi_exam parse_ascii_decimal
convert_digit_alphabets ft_convert_base
digit_balance_right sum_digits
sum_digits digit_balance_right
greatest_common_divisor reduce_fraction lcm
reduce_fraction greatest_common_divisor pgcd
lcm
sum_primes add_prime_sum
ft_is_prime sum_primes
second_distinct maximum_value max
maximum_value second_distinct
sequence_deltas first_steep_drop
first_steep_drop sequence_deltas
reverse_until_zero swap_extremes ft_rev_int_tab
shift_array_left rotate_three
rotate_three shift_array_left
clamp_value transfer_units keep_nearer_zero
keep_nearer_zero clamp_value
assign_to_boxes packing_boxes
packing_boxes assign_to_boxes budget_parcels
order_two_bounds record_bounds
record_bounds order_two_bounds
transfer_units
insert_sorted_reading ft_sort_int_tab sort_int_tab
merge_reading_runs insert_sorted_reading
max_window_sum sum_up_to_limit
sum_up_to_limit max_window_sum
square_side_after align_shifted_pulses
integer_square_floor square_side_after ft_sqrt
align_shifted_pulses drop_sum_by_three
drop_sum_by_three
budget_parcels
stair_paths count_courier_routes
count_courier_routes stair_paths
longest_graph_cycle cycle_detector
cycle_detector longest_graph_cycle
run_brainfuck brainfuck
brainfuck run_brainfuck
prime_factorization fprime
ft_is_prime prime_factorization
evaluate_rpn rpn_calc do_op
rpn_calc evaluate_rpn
md5_text
flag_transition_count common_bits
common_bits flag_transition_count
swap_outer_pairs swap_equal_nibbles swap_bits
swap_equal_nibbles swap_outer_pairs
reverse_byte_bits exchange_byte_halves
exchange_byte_halves reverse_byte_bits reverse_bits
show_byte_bits print_bits
print_bits show_byte_bits
toggle_control_flags options
options toggle_control_flags
channel_checksum_slot lowest_active_channel
lowest_active_channel channel_checksum_slot
is_power_of_two
is_power_of_2
common_bits is_power_of_two is_power_of_2
show_memory_rows print_memory ft_print_memory
show_hex_rows show_memory_rows
show_control_codes ft_putstr_non_printable
list_sum_until list_add_values
list_add_values list_sum_until
list_count_even ft_list_size list_node_count
list_node_count list_count_even
list_last_occurrence list_first_value
list_first_value list_last_occurrence
list_first_descent list_swap_neighbor_values
list_swap_neighbor_values list_first_descent
count_left_only_nodes count_leaves
count_leaves count_left_only_nodes
tree_even_depth_sum sum_tree
sum_tree tree_even_depth_sum
remove_matching_nodes remove_negative_prefix
remove_negative_prefix remove_matching_nodes ft_list_remove_if
sort_linked_list sort_list
list_swap_neighbor_values sort_linked_list
visit_linked_list ft_list_foreach
ft_list_size visit_linked_list
allocate_steps_out make_calibration_steps
allocate_zip_sums merge_reading_runs
merge_reading_runs allocate_zip_sums
duplicate_lowercase_text ft_strdup clone_text_core
clone_text_core reverse_copy
allocate_int_interval ft_range
allocate_range_out ft_ultimate_range
allocate_reverse_interval ft_rrange
ft_rrange ft_range_exam
format_integer_base format_decimal ft_itoa print_hex
format_decimal format_integer_base ft_itoa_base
split_by_separators ft_split
split_ascii_whitespace ft_split_exam
split_words_and_spaces split_ascii_whitespace
join_nonempty_words ft_strjoin
stream_tag_lines count_stdin_lines
count_stdin_lines stream_tag_lines
stream_crlf_to_lf normalize_stdin_tabs
normalize_stdin_tabs stream_crlf_to_lf
mask_stream_values stream_record_edges
stream_record_edges mask_stream_values stream_first_chunk
move_box_inside move_point
move_point move_box_inside point_quadrant
point_quadrant expire_ticket
event_window.h sensor_band.h
sensor_band.h event_window.h
grid_point.h ft_point.h
grid_cell.h grid_dimensions.h
int_magnitude.h ft_abs.h
char_tools.h ft.h
multiple_status.h ft_boolean.h
build_word_entries ft_strs_to_tab
show_bracketed_entries ft_show_tab
join_route_parts inventory_labels
inventory_labels even_report
even_report sign_panel
sign_panel
count_with_filter find_first_state count_approved_neighbors
find_first_state count_with_filter
apply_until_limit choose_last_top_score
choose_last_top_score apply_until_limit
combine_values join_pairs_in_place
join_pairs_in_place combine_values
show_program_filename ft_print_program_name
ft_print_params ft_rev_params
show_arguments_descending ft_sort_params
show_first_argument aff_last_param has_argument
show_last_argument aff_first_param show_first_argument
arg_initials show_last_argument
print_first_word last_word
show_last_word print_first_word first_word
print_first_word show_last_word
wrap_nonempty_args interleave_strings
interleave_strings wrap_nonempty_args
union_characters intersect_characters inter
intersect_characters union_characters union
hidenp match_subsequence wdmatch
wdmatch hidenp
letter_frequencies count_alpha repeat_alpha repeat_letters
count_alpha letter_frequencies
expand_word_spacing epur_str normalize_word_spaces
normalize_word_spaces expand_str expand_word_spacing
reverse_word_order rostring rotate_first_word
rotate_first_word reverse_word_order rev_wstr
camel_to_snake
capitalize_route camel_to_snake
show_arguments paramsum
show_decimal_value tab_mult
fizz_buzz fizzbuzz
fizzbuzz fizz_buzz
flood_fill label_islands count_island
label_islands flood_fill
sort_words_by_length ord_alphlong
ord_alphlong sort_words_by_length
infin_mult infin_add
infin_add infin_mult add_decimal_strings
double_factorial_loop ft_iterative_factorial
double_factorial_recursive ft_recursive_factorial
two_power_loop ft_iterative_power
two_power_recursive ft_recursive_power
lucas_term ft_fibonacci
is_composite_number ft_is_prime
previous_prime ft_find_next_prime
count_corner_queen_layouts ft_ten_queens_puzzle
set_through_three ft_ultimate_ft
increment_at_address ft_ft
set_to_zero increment_at_address
exchange_chars ft_swap
split_minutes ft_div_mod
store_remainder_first ft_ultimate_div_mod
write_until_newline ft_putstr
copy_first_word ft_strcpy
copy_space_padded ft_strncpy
is_letter_or_dash ft_str_is_alpha
is_binary_text ft_str_is_numeric
is_lower_or_underscore ft_str_is_lowercase
is_upper_or_digit ft_str_is_uppercase
is_printable_line ft_str_is_printable
uppercase_ascii_prefix ft_strupcase
lowercase_ascii_prefix ft_strlowcase
copy_and_count_written ft_strlcpy
compare_folded_text ft_strcmp
same_initial_bytes ft_strncmp
append_with_space ft_strcat
append_before_dash ft_strncat
append_record_with_limit ft_strlcat
first_word_length count_words
"""

def _novas():
    novas = {}

    def funcao_nova(base, nome, pt, en, assinatura, casos, resultado, corpo):
        banco = {}
        funcao(nome, pt, en, assinatura, resultado, casos, banco=banco)
        codigo = corpo.strip("\n")
        novas[base] = banco[nome], {f"{nome}.c": f"{assinatura}\n{{\n{codigo}\n}}\n"}

    funcao_nova("ft_strlen", "strlen_until_tab",
        "Retorne quantos bytes vêm antes da primeira tabulação horizontal ou do fim da cadeia. Um espaço comum conta como byte.",
        "Return the number of bytes before the first horizontal tab or the end of the string. A regular space counts as one byte.",
        "int strlen_until_tab(const char *text)",
        [(("abc\tdef",), "3"), (("\tabc",), "0"), (("a b",), "3"), (("",), "0")],
        'printf("%d", strlen_until_tab(argv[1]));',
        r"""
    int length = 0;

    while (text[length] && text[length] != '\t')
        length++;
    return length;
""")
    funcao_nova("char_to_digit", "hex_char_to_digit",
        "Converta um símbolo hexadecimal em um inteiro de 0 a 15. Aceite letras maiúsculas e minúsculas. Retorne -1 para qualquer outro símbolo.",
        "Convert a hexadecimal character to an integer from 0 through 15. Accept letters in either case. Return -1 for any other character.",
        "int hex_char_to_digit(char digit)",
        [(("0",), "0"), (("9",), "9"), (("a",), "10"), (("F",), "15"), (("g",), "-1"), (("-",), "-1")],
        'printf("%d", hex_char_to_digit(argv[1][0]));',
        """
    if (digit >= '0' && digit <= '9')
        return digit - '0';
    if (digit >= 'A' && digit <= 'F')
        return digit - 'A' + 10;
    if (digit >= 'a' && digit <= 'f')
        return digit - 'a' + 10;
    return -1;
""")
    funcao_nova("digit_to_char", "digit_to_hex_char",
        "Converta um inteiro de 0 a 15 em seu dígito hexadecimal maiúsculo. Retorne '?' fora dessa faixa.",
        "Convert an integer from 0 through 15 to its uppercase hexadecimal digit. Return '?' outside that range.",
        "char digit_to_hex_char(int value)",
        [(("0",), "0"), (("9",), "9"), (("10",), "A"), (("15",), "F"), (("16",), "?"), (("-1",), "?")],
        'printf("%c", digit_to_hex_char(atoi(argv[1])));',
        """
    if (value >= 0 && value < 10)
        return '0' + value;
    if (value >= 10 && value < 16)
        return 'A' + (value - 10);
    return '?';
""")

    banco = {}
    nome = "print_nonempty_params_back"
    programa(
        nome,
        "Escreva os argumentos não vazios do último ao primeiro, um por linha. Ignore o nome do programa.",
        "Print nonempty arguments from last to first, one per line. Skip the program name.",
        [(("sol", "", "lua"), "lua\nsol\n"), (("", ""), ""), (("a b",), "a b\n"), ((), "")],
        banco=banco,
    )
    novas["ft_print_params"] = (banco[nome], {f"{nome}.c": r"""#include <unistd.h>

int main(int argc, char **argv)
{
    int i = argc - 1;
    int j;

    while (i > 0)
    {
        j = 0;
        while (argv[i][j])
        {
            write(1, &argv[i][j], 1);
            j++;
        }
        if (j > 0)
            write(1, "\n", 1);
        i--;
    }
    return 0;
}
"""})

    ex = EXERCICIOS_UNIFICADOS["md5_text"]
    novas["md5_text"] = (
        replace(ex, nome="md5_uppercase", arquivo_entrega=ex.arquivo,
                pt=ex.pt.replace("minúsculos", "maiúsculos"), en=ex.en.replace("lowercase", "uppercase"),
                casos=tuple(replace(caso, saida=caso.saida.upper()) for caso in ex.casos)),
        {ex.arquivo: SOLUCOES_UNIFICADAS[ex.nome][ex.arquivo].replace("0123456789abcdef", "0123456789ABCDEF")},
    )
    ex = EXERCICIOS_UNIFICADOS["check_mate"]
    fonte = SOLUCOES_UNIFICADAS[ex.nome][ex.arquivo]
    novas["check_mate"] = (
        replace(ex, nome="check_mate_pawns_down", arquivo_entrega=ex.arquivo,
                pt=ex.pt.replace("para cima", "para baixo"), en=ex.en.replace("upward", "downward"),
                casos=tuple(replace(caso, entrada=caso.entrada[::-1]) for caso in ex.casos)),
        {ex.arquivo: fonte.replace("piece == 'P' && dy == 1", "piece == 'P' && dy == -1")},
    )
    ex = EXERCICIOS_UNIFICADOS["moment"]
    novo_pt = "Aloque um texto em inglês para duration segundos, em segundos abaixo de 60 e em minutos inteiros a partir de 60. Use as formas singular e plural e termine com ' ago.'."
    novo_en = "Allocate English text for duration seconds, using seconds below 60 and whole minutes from 60 onward. Use singular and plural forms and end with ' ago.'."
    casos = tuple(Caso((str(valor),), f"{n} {unidade}{plural} ago.\n".encode())
                  for valor, n, unidade, plural in ((0, 0, "second", "s"), (1, 1, "second", ""),
                  (59, 59, "second", "s"), (60, 1, "minute", ""), (119, 1, "minute", ""),
                  (3600, 60, "minute", "s")))
    fonte = SOLUCOES_UNIFICADAS[ex.nome][ex.arquivo]
    novas["moment"] = (
        replace(ex, nome="moment_minutes", arquivo_entrega=ex.arquivo, pt=novo_pt, en=novo_en, casos=casos),
        {ex.arquivo: fonte.replace("i < 4", "i < 1").replace("{2592000,86400,3600,60,1}", "{60,1}").replace(
            '{"month","day","hour","minute","second"}', '{"minute","second"}')},
    )
    return novas


@dataclass(frozen=True)
class Variacao:
    base: str
    conteudo: str
    exercicio: Exercicio
    solucoes: dict[str, str]

    @property
    def titulo(self):
        return nome_exibido(self.conteudo)

    @property
    def dificuldade(self):
        return DIFICULDADES_UNIFICADAS.get(self.conteudo, DIFICULDADES_UNIFICADAS[self.base])

    @property
    def formato(self):
        return FORMATOS_UNIFICADOS.get(self.conteudo)

    def resumo(self, idioma="pt"):
        def frases(exercicio):
            texto = exercicio.pt if idioma == "pt" else exercicio.en
            return re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Þ])", " ".join(texto.split()))

        originais = set(frases(EXERCICIOS_UNIFICADOS[self.base]))
        novas = frases(self.exercicio)
        return next((frase for frase in novas if frase not in originais), novas[0])

    def titulo_completo(self, idioma="pt"):
        origem = nome_exibido(self.base)
        prefixo = f"Variação de {origem}" if idioma == "pt" else f"Variation of {origem}"
        return f"{prefixo} · {self.titulo}"

    def dicas(self, idioma="pt"):
        return paginas_de_dicas(replace(self.exercicio, nome=self.conteudo), idioma)


def _construir():
    pares = {}
    for _, grupo in MODELOS:
        meio = len(grupo) // 2
        for base, variante in zip(grupo[:meio], grupo[meio:], strict=True):
            pares.update({base: variante, variante: base})

    for linha in PARES.splitlines():
        if linha.strip():
            destino, *bases = linha.split()
            for base in bases:
                if base in pares:
                    raise ValueError(f"Variação duplicada para {base}")
                pares[base] = destino

    novas = _novas()
    if pares.keys() | novas.keys() != EXERCICIOS_UNIFICADOS.keys():
        raise ValueError("É preciso cadastrar uma variação para cada exercício do catálogo.")
    variacoes = {}
    for base in EXERCICIOS_UNIFICADOS:
        if base in novas:
            ex, fontes = novas[base]
        else:
            destino = pares[base]
            ex = EXERCICIOS_UNIFICADOS[destino]
            fontes = SOLUCOES_UNIFICADAS[destino]
        if ex.pt == EXERCICIOS_UNIFICADOS[base].pt:
            raise ValueError(f"A variação de {base} precisa de um contrato diferente.")
        argv0 = ex.argv0
        if ex.nome in {"show_program_filename", "show_program_invocation"}:
            argv0 = f"./{ex.nome}"
        exercicio = replace(ex, nome=f"var_{base}", arquivo_entrega=ex.arquivo, argv0=argv0)
        variacoes[base] = Variacao(base, ex.nome, exercicio, fontes)
    return variacoes


VARIACOES = _construir()
VARIACOES_POR_ID = {var.exercicio.nome: var for var in VARIACOES.values()}
