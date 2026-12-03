"""Distribuição dos exercícios por módulo e por nível de prova."""
from .banco import BANCO as PROPRIOS
from .modulos import BANCO as ESTUDO, MODULOS
from .unificado import DIFICULDADES_UNIFICADAS, MODULOS_UNIFICADOS


BANCO = {**PROPRIOS, **ESTUDO}

# Cada linha é um nível. Os níveis de entrada misturam programas pequenos,
# saídas exatas e funções simples antes de cobrar estruturas e alocação.
PERFIS = (
    ("Exam 00", 240, 10, (
        "etiqueta_curta duas_bordas",
        "ler_posicoes_pares entre_maiusculas",
        "linha_de_onda barras_em_tres_linhas",
        "faixas_de_sinal separar_por_virgulas",
        "iniciais_dos_argumentos separadores_de_argumentos",
        "trocar_extremos limitar_valor",
        "repetir_marcas desenhar_degraus",
        "contar_palavras prefixo_comum",
        "apagar_tracos mascarar_digitos",
        "comprimir_vizinhos contar_trocas_de_caixa",
    )),
    ("Exam 01", 240, 10, (
        "duas_bordas intercalar_textos",
        "faixas_de_sinal ler_posicoes_pares",
        "contar_sinais_iguais repetir_marcas",
        "trocar_extremos deslocar_tres",
        "juntar_limitado indice_depois",
        "digito_final somar_digitos",
        "comprimir_vizinhos maior_bloco",
        "balancear_parenteses contar_trocas_de_caixa",
        "somar_ate_limite bits_em_comum",
        "recuar_vetor reduzir_fracao",
    )),
    ("Exam 02", 240, 10, (
        "linha_de_onda etiqueta_curta",
        "separar_por_virgulas intercalar_textos",
        "contar_palavras prefixo_comum",
        "repetir_marcas desenhar_degraus",
        "bits_em_comum troca_de_nibbles_iguais",
        "mover_ponto quadrante_ponto",
        "segundo_distinto maior_soma_janela",
        "contar_linhas_stdin normalizar_tabs_stdin",
        "copiar_sem_algarismos duplicar_invertido",
        "faixa_par reduzir_fracao",
    )),
    ("Exame final", 480, 6, (
        "linha_de_onda barras_em_tres_linhas",
        "etiqueta_curta duas_bordas",
        "entre_maiusculas ler_posicoes_pares",
        "iniciais_dos_argumentos separadores_de_argumentos",
        "faixas_de_sinal intercalar_textos",
        "limitar_valor deslocar_tres",
        "mascarar_digitos apagar_tracos",
        "contar_palavras contar_trocas_de_caixa",
        "prefixo_comum juntar_limitado",
        "comprimir_vizinhos balancear_parenteses",
        "troca_de_nibbles_iguais bits_em_comum",
        "caminhos_degraus maior_bloco",
        "recuar_vetor maior_soma_janela",
        "duplicar_invertido copiar_sem_algarismos",
        "contar_com_filtro combinar_valores",
        "lista_soma_ate ultima_ocorrencia_lista",
        "contar_folhas somar_arvore",
    )),
)


def grupos_do_perfil(perfil):
    return tuple(tuple(nomes.split()) for nomes in perfil[3])


EXAMES = {nome: BANCO[nome] for perfil in PERFIS for grupo in grupos_do_perfil(perfil) for nome in grupo}

def _fatiar(lista, partes):
    tamanho = len(lista)
    return tuple(
        " ".join(lista[(i * tamanho) // partes:((i + 1) * tamanho) // partes])
        for i in range(partes)
    )


_ORDENADOS_TERMINAL = [nome for _, _, _, grupo in MODULOS_UNIFICADOS for nome in grupo]
_FACEIS = [n for n in _ORDENADOS_TERMINAL if DIFICULDADES_UNIFICADAS[n] == "easy"]
_MEDIOS = [n for n in _ORDENADOS_TERMINAL if DIFICULDADES_UNIFICADAS[n] == "medium"]
_AVANCADOS = [n for n in _ORDENADOS_TERMINAL if DIFICULDADES_UNIFICADAS[n] == "hard"]

# Faixas do treino tradicional, na ordem em que os níveis aparecem no sorteio.
DIFICULDADES_TERMINAL = ("Fácil",) * 5 + ("Médio",) * 4 + ("Avançado",)
GRUPOS_TERMINAL = (
    *_fatiar(_FACEIS, 5),
    *_fatiar(_MEDIOS, 4),
    " ".join(_AVANCADOS),
)

PROVA_LOCAL = ("Prova de C", 300, 10)
PROVA_QUANTIDADE = 10
PROVA_EXTRAS = 3
PROVA_FACEIS_MIN = 2
PROVA_VARIADOS = "variados"
TREINO_LIVRE = ("Treino de C", None, 0, GRUPOS_TERMINAL)


# Lista mínima cujo conteúdo permite resolver cada desafio de Variados.
_EXTRAS_POR_LISTA = {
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


def _recortes_prova():
    extras_disponiveis = set(next(grupo for codigo, _, _, grupo in MODULOS_UNIFICADOS if codigo == "VARIADOS"))
    listas, extras, recortes = [], [], {}
    for codigo, _, _, grupo in MODULOS_UNIFICADOS:
        if codigo == "VARIADOS":
            continue
        listas.extend(grupo)
        novos_extras = _EXTRAS_POR_LISTA.get(codigo, "").split()
        if not set(novos_extras) <= extras_disponiveis:
            raise ValueError(f"Desafio extra desconhecido em {codigo}")
        extras.extend(novos_extras)
        recortes[codigo] = (tuple(listas), tuple(extras))
    recortes["all"] = (tuple(listas), tuple(sorted(extras_disponiveis)))
    return recortes


RECORTES_PROVA = _recortes_prova()
