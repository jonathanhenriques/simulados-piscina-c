"""Percursos por competências e assuntos transversais do catálogo próprio."""

# A ordem de cada contexto vai dos fundamentos às aplicações.
CONTEXTOS = (
    ("C00", "Saída, condições e laços", "Output, branches and loops", (
        "beacon_line", "three_line_bars", "draw_stairs", "lamp_cycle",
        "print_tally", "print_locker_labels", "print_signal_panel",
        "countdown_marks", "draw_hollow_corner",
    )),
    ("C01", "Ponteiros e alteração de valores", "Pointers and updating values", (
        "clamp_value", "order_two_bounds", "assign_to_boxes", "rotate_three",
        "record_bounds", "transfer_units", "count_words", "shift_array_left",
        "insert_sorted_reading",
    )),
    ("C02", "Leitura e edição de texto", "Reading and editing strings", (
        "strip_hyphens", "mask_digits", "swap_extremes", "copy_after_slash",
        "trim_tag_edges", "capitalize_route", "mask_bracket_digits",
        "compress_neighbors", "between_uppercase",
    )),
    ("C03", "Comparação, busca e junção de textos", "Comparing, finding and joining strings", (
        "common_prefix", "index_after", "shared_tail_length",
        "compare_digit_counts", "join_within_capacity", "find_path_segment",
        "join_route_parts",
    )),
    ("C04", "Texto, dígitos e conversão", "Strings, digits and conversion", (
        "last_digit", "sum_digits", "digit_balance_right", "read_badge_suffix",
        "ticket_minutes", "read_lamp_code",
    )),
    ("C05", "Laços numéricos e recursão", "Numeric loops and recursion", (
        "budget_parcels", "sum_up_to_limit", "square_side_after",
        "align_shifted_pulses", "drop_sum_by_three", "stair_paths",
        "count_courier_routes",
    )),
    ("C06", "Argumentos da linha de comando", "Command-line arguments", (
        "arg_initials", "spot_marker", "reverse_arg_endings", "read_even_positions",
        "arg_separators", "wrap_nonempty_args", "longest_label",
        "route_arg_flags", "interleave_strings",
    )),
    ("C07", "Alocação e cópia de dados", "Allocation and data copying", (
        "reverse_copy", "make_calibration_steps", "allocate_zip_sums",
        "even_range", "clone_text_core", "copy_without_digits", "copy_even_tokens",
        "merge_reading_runs",
    )),
    ("C08", "Estruturas e cabeçalhos", "Structures and headers", (
        "point_quadrant", "move_point", "sensor_band.h", "grid_dimensions.h",
        "expire_ticket", "move_box_inside", "event_window.h",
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
    )),
    ("C13", "Árvores binárias", "Binary trees", (
        "count_leaves", "sum_tree", "tree_even_depth_sum", "count_left_only_nodes",
    )),
)

_POR_CONTEXTO = {codigo: grupo for codigo, _, _, grupo in CONTEXTOS}

ASSUNTOS = (
    ("argumentos", "Argumentos (argc e argv)", "Arguments (argc and argv)", (
        *_POR_CONTEXTO["C06"], "split_commas", "sign_ranges", "two_borders",
        "repeat_marks", "short_label", "group_digits_first",
    )),
    ("bits", "Operações com bits", "Bitwise operations", (
        "common_bits", "swap_equal_nibbles", "flag_transition_count",
        "swap_outer_pairs", "toggle_control_flags", "channel_checksum_slot",
        "lowest_active_channel",
    )),
    ("compilacao", "Compilação separada", "Separate compilation", _POR_CONTEXTO["C09"]),
    ("conversao", "Conversão e aritmética", "Conversion and arithmetic", (
        *_POR_CONTEXTO["C04"], "reduce_fraction", "packing_boxes",
        "assign_to_boxes", "sum_up_to_limit", "budget_parcels",
        "align_shifted_pulses", "square_side_after",
    )),
    ("estruturas", "Structs e cabeçalhos", "Structs and headers", _POR_CONTEXTO["C08"]),
    ("fluxos", "Entrada padrão (stdin)", "Standard input (stdin)", _POR_CONTEXTO["C10"]),
    ("lacos", "Laços, condições e saída", "Loops, branches and output", (
        *_POR_CONTEXTO["C00"], "draw_meter", "draw_bridge", "mark_spacing",
        "wave_line", "print_double_band", "print_gate", "seat_map_row",
        "draw_waypoints", "balance_parentheses", "sum_up_to_limit", "budget_parcels",
    )),
    ("listas", "Listas ligadas", "Linked lists", _POR_CONTEXTO["C12"]),
    ("memoria", "Alocação de memória", "Memory allocation", _POR_CONTEXTO["C07"]),
    ("ponteiros", "Ponteiros", "Pointers", (
        *_POR_CONTEXTO["C01"], "keep_nearer_zero", "strip_hyphens",
        "mask_digits", "join_within_capacity", "move_point", "expire_ticket",
        "move_box_inside", "list_swap_neighbor_values", "remove_negative_prefix",
    )),
    ("callbacks", "Ponteiros para funções", "Function pointers", _POR_CONTEXTO["C11"]),
    ("recursao", "Recursão", "Recursion", (
        "drop_sum_by_three", "stair_paths", "count_courier_routes", *_POR_CONTEXTO["C13"],
    )),
    ("strings", "Strings e caracteres", "Strings and characters", (
        *_POR_CONTEXTO["C02"], *_POR_CONTEXTO["C03"], *_POR_CONTEXTO["C04"],
        "largest_block", "count_words", "count_case_switches", "cut_single_hash",
        "spot_marker", "longest_label", "split_commas", "interleave_strings",
        "group_digits_first", "short_label", "two_borders", "repeat_marks",
        "balance_parentheses", "copy_without_digits", "clone_text_core", "copy_even_tokens",
    )),
    ("vetores", "Vetores e ordenação", "Arrays and sorting", (
        "shift_array_left", "max_window_sum", "sequence_deltas", "first_steep_drop",
        "insert_sorted_reading", "rising_run_length", "second_distinct",
        "compact_zero_tail", "count_matching_signs", "reverse_copy", "allocate_zip_sums",
        "merge_reading_runs", "join_pairs_in_place", "count_approved_neighbors",
    )),
    ("arvores", "Árvores binárias", "Binary trees", _POR_CONTEXTO["C13"]),
)
