"""Percursos por competências e assuntos transversais do catálogo próprio."""
from .modelos import COLECOES
from .listas42 import LISTAS_42
from .unificado import DIFICULDADES_UNIFICADAS, MODELOS

# A ordem de cada contexto vai dos fundamentos às aplicações.
_CONTEXTOS = (
    ("C00", "Saída, condições e laços", "Output, branches and loops", (
        "beacon_line", "three_line_bars", "draw_stairs", "lamp_cycle",
        "print_tally", "print_locker_labels", "print_signal_panel",
        "countdown_marks", "draw_hollow_corner", "print_literal_a", "fizz_buzz",
        "show_byte_bits", "exchange_byte_halves", "decimal_countdown",
        "show_decimal_digits", "alternate_alphabet_case",
    )),
    ("C01", "Ponteiros e alteração de valores", "Pointers and updating values", (
        "clamp_value", "order_two_bounds", "assign_to_boxes", "rotate_three",
        "record_bounds", "transfer_units", "count_words", "shift_array_left",
        "insert_sorted_reading", "maximum_value",
    )),
    ("C02", "Leitura e edição de texto", "Reading and editing strings", (
        "strip_hyphens", "mask_digits", "swap_extremes", "copy_after_slash",
        "trim_tag_edges", "capitalize_route", "mask_bracket_digits",
        "compress_neighbors", "between_uppercase", "replace_characters",
        "invert_letter_case", "rotate_letters", "reverse_text", "match_brackets",
        "alphabet_mirror", "is_text_palindrome", "show_memory_rows",
    )),
    ("C03", "Comparação, busca e junção de textos", "Comparing, finding and joining strings", (
        "common_prefix", "index_after", "shared_tail_length",
        "compare_digit_counts", "join_within_capacity", "find_path_segment",
        "join_route_parts", "intersect_characters", "union_characters", "match_subsequence",
    )),
    ("C04", "Texto, dígitos e conversão", "Strings, digits and conversion", (
        "last_digit", "sum_digits", "digit_balance_right", "read_badge_suffix",
        "ticket_minutes", "read_lamp_code", "parse_ascii_decimal", "add_decimal_strings",
        "is_decimal_palindrome", "reverse_byte_bits", "is_power_of_two",
    )),
    ("C05", "Laços numéricos e recursão", "Numeric loops and recursion", (
        "budget_parcels", "sum_up_to_limit", "square_side_after",
        "align_shifted_pulses", "drop_sum_by_three", "stair_paths",
        "count_courier_routes", "run_brainfuck", "label_islands", "longest_graph_cycle",
        "sum_primes", "greatest_common_divisor", "prime_factorization", "evaluate_rpn",
    )),
    ("C06", "Argumentos da linha de comando", "Command-line arguments", (
        "arg_initials", "spot_marker", "reverse_arg_endings", "read_even_positions",
        "arg_separators", "wrap_nonempty_args", "longest_label",
        "route_arg_flags", "interleave_strings", "show_first_argument", "show_last_argument",
        "print_first_word",
        "find_letter", "repeat_letters", "normalize_word_spaces", "rotate_first_word",
        "reverse_word_order", "letter_frequencies", "sort_words_by_length", "match_subsequence",
        "show_last_word", "expand_word_spacing", "camel_to_snake",
    )),
    ("C07", "Alocação e cópia de dados", "Allocation and data copying", (
        "reverse_copy", "make_calibration_steps", "allocate_zip_sums",
        "even_range", "clone_text_core", "copy_without_digits", "copy_even_tokens",
        "merge_reading_runs", "format_decimal", "split_ascii_whitespace", "format_integer_base",
    )),
    ("C08", "Estruturas e cabeçalhos", "Structures and headers", (
        "point_quadrant", "move_point", "sensor_band.h", "grid_dimensions.h",
        "expire_ticket", "move_box_inside", "event_window.h", "md5_text",
    )),
    ("C09", "Compilação em arquivos separados", "Multi-file compilation", (
        "even_report", "sign_panel", "inventory_labels",
    )),
    ("C10", "Entrada e saída via terminal", "Terminal input and output", (
        "stream_first_chunk", "count_stdin_lines", "normalize_stdin_tabs",
        "stream_tag_lines", "mask_stream_values", "stream_crlf_to_lf",
        "stream_record_edges",
    )),
    ("C11", "Ponteiros para funções", "Function pointers", (
        "find_first_state", "count_with_filter", "combine_values",
        "count_approved_neighbors", "choose_last_top_score", "apply_until_limit",
        "join_pairs_in_place",
    )),
    ("C12", "Listas ligadas", "Linked lists", (
        "list_count_even", "list_last_occurrence", "list_sum_until",
        "list_first_descent", "list_swap_neighbor_values", "remove_negative_prefix",
        "visit_linked_list", "sort_linked_list", "remove_matching_nodes",
    )),
    ("C13", "Árvores binárias", "Binary trees", (
        "count_leaves", "sum_tree", "tree_even_depth_sum", "count_left_only_nodes",
    )),
)

_MODELOS = dict(MODELOS)
CONTEXTOS = tuple(
    (codigo, f"Modelo lista {codigo}", f"{codigo} practice list", (*_MODELOS.get(codigo, ()), *grupo))
    for codigo, _, _, grupo in _CONTEXTOS
)
_POR_CONTEXTO = {codigo: grupo for codigo, _, _, grupo in _CONTEXTOS}

_ASSUNTOS = (
    ("variaveis", "Declarar variáveis (básico)", "Declaring variables (basic)", ("last_digit",)),
    ("whiles", "While (básico)", "While loops (basic)", ("draw_meter", "last_digit")),
    ("write", "Saída padrão (write)", "Standard output (write)", ("beacon_line", "three_line_bars", "wave_line", *_POR_CONTEXTO["C00"])),
    ("condicoes", "If e else", "If and else", ("order_two_bounds", "assign_to_boxes", "clamp_value")),
    ("caracteres", "Caracteres ASCII", "ASCII characters", ("last_digit", "mask_digits", "rotate_letters", "invert_letter_case", "alphabet_mirror")),
    ("para-caracteres", "Conversão para caracteres", "Number-to-character conversion", ("print_locker_labels", "format_decimal", "format_integer_base")),
    ("para-numeros", "Conversão para números", "String-to-number conversion", ("last_digit", "sum_digits", "ticket_minutes", "sign_ranges", "parse_ascii_decimal")),
    ("argc", "argc", "argc", _POR_CONTEXTO["C06"]),
    ("argv", "argv", "argv", _POR_CONTEXTO["C06"]),
    ("ponteiros-1", "Ponteiros 1", "Pointers 1", ()),
    ("ponteiros-2", "Ponteiros 2", "Pointers 2", ("order_two_bounds", "assign_to_boxes", "move_point", "record_bounds")),
    ("listas-1", "Percorrer listas 1", "Traversing lists 1", ()),
    ("listas-2", "Percorrer listas 2", "Traversing lists 2", ("list_count_even",)),
    ("classicas", "Funções padrão ou clássicas", "Standard and classic functions", ("join_within_capacity", "common_prefix", "parse_ascii_decimal", "format_decimal")),
    ("malloc", "malloc", "malloc", _POR_CONTEXTO["C07"]),
    ("headers", "Cabeçalhos (.h)", "Headers (.h)", ("sensor_band.h", "grid_dimensions.h", "event_window.h")),
    ("ordenacao", "Ordenação", "Sorting", ("insert_sorted_reading", "second_distinct", "sort_words_by_length", "sort_linked_list")),
    ("argumentos", "Argumentos (argc e argv)", "Arguments (argc and argv)", (
        *_POR_CONTEXTO["C06"], "split_commas", "sign_ranges", "two_borders",
        "repeat_marks", "short_label", "group_digits_first",
    )),
    ("bits", "Operações com bits", "Bitwise operations", (
        "common_bits", "swap_equal_nibbles", "flag_transition_count",
        "swap_outer_pairs", "toggle_control_flags", "channel_checksum_slot",
        "lowest_active_channel", "show_byte_bits", "exchange_byte_halves", "md5_text",
        "reverse_byte_bits", "is_power_of_two", "show_memory_rows",
    )),
    ("compilacao", "Compilação separada", "Separate compilation", _POR_CONTEXTO["C09"]),
    ("conversao", "Conversão e aritmética", "Conversion and arithmetic", (
        *_POR_CONTEXTO["C04"], "reduce_fraction", "packing_boxes",
        "assign_to_boxes", "sum_up_to_limit", "budget_parcels",
        "align_shifted_pulses", "square_side_after", "sum_primes", "greatest_common_divisor",
        "prime_factorization", "evaluate_rpn", "format_integer_base",
    )),
    ("estruturas", "Structs e cabeçalhos", "Structs and headers", _POR_CONTEXTO["C08"]),
    ("fluxos", "Entrada padrão (stdin)", "Standard input (stdin)", _POR_CONTEXTO["C10"]),
    ("lacos", "Laços, condições e saída", "Loops, branches and output", (
        *_POR_CONTEXTO["C00"], "draw_meter", "draw_bridge", "mark_spacing",
        "wave_line", "print_double_band", "print_gate", "seat_map_row",
        "draw_waypoints", "balance_parentheses", "sum_up_to_limit", "budget_parcels", "run_brainfuck",
        "show_memory_rows",
    )),
    ("listas", "Listas ligadas", "Linked lists", _POR_CONTEXTO["C12"]),
    ("memoria", "Alocação de memória", "Memory allocation", _POR_CONTEXTO["C07"]),
    ("ponteiros", "Ponteiros", "Pointers", (
        *_POR_CONTEXTO["C01"], "keep_nearer_zero", "strip_hyphens",
        "mask_digits", "join_within_capacity", "move_point", "expire_ticket",
        "move_box_inside", "list_swap_neighbor_values", "remove_negative_prefix",
    )),
    ("callbacks", "Ponteiros para funções", "Function pointers", (
        *_POR_CONTEXTO["C11"], "visit_linked_list", "sort_linked_list",
    )),
    ("recursao", "Recursão", "Recursion", (
        "drop_sum_by_three", "stair_paths", "count_courier_routes", "label_islands",
        "longest_graph_cycle", *_POR_CONTEXTO["C13"],
    )),
    ("strings", "Strings e caracteres", "Strings and characters", (
        *_POR_CONTEXTO["C02"], *_POR_CONTEXTO["C03"], *_POR_CONTEXTO["C04"],
        "largest_block", "count_words", "count_case_switches", "cut_single_hash",
        "spot_marker", "longest_label", "split_commas", "interleave_strings",
        "group_digits_first", "short_label", "two_borders", "repeat_marks",
        "balance_parentheses", "copy_without_digits", "clone_text_core", "copy_even_tokens",
        "print_first_word", "find_letter", "repeat_letters", "normalize_word_spaces",
        "rotate_first_word", "reverse_word_order", "letter_frequencies", "sort_words_by_length",
        "split_ascii_whitespace", "show_last_word", "expand_word_spacing", "camel_to_snake",
    )),
    ("vetores", "Vetores e ordenação", "Arrays and sorting", (
        "shift_array_left", "max_window_sum", "sequence_deltas", "first_steep_drop",
        "insert_sorted_reading", "rising_run_length", "second_distinct",
        "compact_zero_tail", "count_matching_signs", "reverse_copy", "allocate_zip_sums",
        "merge_reading_runs", "join_pairs_in_place", "count_approved_neighbors",
        "maximum_value", "label_islands", "sort_words_by_length",
    )),
    ("arvores", "Árvores binárias", "Binary trees", _POR_CONTEXTO["C13"]),
)

_NUMERADOS = {"ponteiros-1", "ponteiros-2", "listas-1", "listas-2"}


def _exercicios_do_assunto(codigo, existentes):
    tags = {
        "ponteiros": {"ponteiros", "ponteiros-1", "ponteiros-2"},
        "listas": {"listas", "listas-1", "listas-2"},
        "memoria": {"malloc"},
        "argumentos": {"argumentos", "argc", "argv"},
        "lacos": {"whiles", "condicoes", "write"},
    }.get(codigo, {codigo})
    nomes = dict.fromkeys((*existentes, *(
        nome for lista in (*COLECOES, *LISTAS_42) for nome, assuntos in lista.assuntos.items()
        if tags.intersection(assuntos)
    )))
    if codigo in _NUMERADOS:
        return tuple(nome for nome in nomes if DIFICULDADES_UNIFICADAS[nome] == "easy")
    return tuple(nomes)


ASSUNTOS = tuple((codigo, pt, en, _exercicios_do_assunto(codigo, grupo)) for codigo, pt, en, grupo in _ASSUNTOS)
