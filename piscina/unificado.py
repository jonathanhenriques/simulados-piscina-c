"""Catálogo unificado (Web e Terminal Linux) com nomes em inglês, ordem dos PDFs e dificuldades."""
from dataclasses import replace
from pathlib import Path
import re
import shlex

from .banco import Caso, FORMATOS_DE_TESTE
from .corretor import SEPARADOR_TEXTO, esperado_visivel
from .desafios_web import BANCO_WEB, COBERTURA, TEMAS_WEB
from .modulos import BANCO as ESTUDO, MODULOS
from .banco import BANCO as PROPRIOS


TEMAS_EN = (
    "Output and loops", "Pointers and values", "Editing strings",
    "Comparing and joining", "Strings and numbers", "Loops and recursion",
    "Command-line arguments", "Memory allocation", "Structures and headers",
    "Separate C compilation", "Input and output", "Function pointers",
    "Linked lists", "Binary trees",
)

TRADUCOES_PROPRIOS = {
    "apagar_tracos": "strip_hyphens",
    "balancear_parenteses": "balance_parentheses",
    "barras_em_tres_linhas": "three_line_bars",
    "bits_em_comum": "common_bits",
    "caminhos_degraus": "stair_paths",
    "combinar_valores": "combine_values",
    "comprimir_vizinhos": "compress_neighbors",
    "contar_com_filtro": "count_with_filter",
    "contar_folhas": "count_leaves",
    "contar_linhas_stdin": "count_stdin_lines",
    "contar_palavras": "count_words",
    "contar_pares_lista": "list_count_even",
    "contar_sinais_iguais": "count_matching_signs",
    "contar_trocas_de_caixa": "count_case_switches",
    "copiar_sem_algarismos": "copy_without_digits",
    "desenhar_degraus": "draw_stairs",
    "deslocar_tres": "rotate_three",
    "digito_final": "last_digit",
    "duas_bordas": "two_borders",
    "entre_maiusculas": "between_uppercase",
    "etiqueta_curta": "short_label",
    "faixas_de_sinal": "sign_ranges",
    "indice_depois": "index_after",
    "iniciais_dos_argumentos": "arg_initials",
    "intercalar_textos": "interleave_strings",
    "ler_posicoes_pares": "read_even_positions",
    "limitar_valor": "clamp_value",
    "linha_de_onda": "wave_line",
    "lista_soma_ate": "list_sum_until",
    "maior_bloco": "largest_block",
    "maior_soma_janela": "max_window_sum",
    "mascarar_digitos": "mask_digits",
    "mover_ponto": "move_point",
    "normalizar_tabs_stdin": "normalize_stdin_tabs",
    "painel_de_sinais": "sign_panel",
    "prefixo_comum": "common_prefix",
    "quadrante_ponto": "point_quadrant",
    "recuar_vetor": "shift_array_left",
    "reduzir_fracao": "reduce_fraction",
    "relatorio_de_pares": "even_report",
    "repetir_marcas": "repeat_marks",
    "segundo_distinto": "second_distinct",
    "separadores_de_argumentos": "arg_separators",
    "separar_por_virgulas": "split_commas",
    "somar_arvore": "sum_tree",
    "somar_ate_limite": "sum_up_to_limit",
    "somar_digitos": "sum_digits",
    "troca_de_nibbles_iguais": "swap_equal_nibbles",
    "trocar_extremos": "swap_extremes",
    "ultima_ocorrencia_lista": "list_last_occurrence",
}

NOMES_INGLES = {
    **{atual: referencia for referencia, atual in COBERTURA.items() if referencia != atual},
    **TRADUCOES_PROPRIOS,
}

RENOMEADOS = {
    "palindromo_mais_a_esquerda": "biggest_pal",
    "verificar_delimitadores": "brackets",
    "interpretador_fita_circular": "brainfuck",
    "camel_para_hifen": "camel_to_snake",
    "histograma_de_letras": "count_alpha",
    "mapa_de_ilhas_diagonais": "count_island",
    "comprimento_do_ciclo": "cycle_detector",
    "mostrar_primeira_palavra": "first_word",
    "eco_pulso": "fizzbuzz",
    "preencher_regiao_com_x": "flood_fill",
    "saudacao_de_boas_vindas": "hello",
    "intersecao_pela_segunda": "inter",
    "expoente_da_potencia_de_dois": "is_power_of_2",
    "ultima_palavra_com_rotulo": "last_word",
    "proximo_encontro": "lcm",
    "indice_do_ultimo_maior": "max",
    "mdc_de_tres": "pgcd",
    "mostrar_bits_do_menor_ao_maior": "print_bits",
    "hexadecimal_com_prefixo": "print_hex",
    "mostrar_blocos_de_oito": "print_memory",
    "espelhar_quatro_bits": "reverse_bits",
    "cifra_de_sete": "rot13",
    "avaliar_posfixa_com_virgulas": "rpn_calc",
    "substituir_byte_no_argumento": "search_and_replace",
    "hifen_para_camel": "snake_to_camel",
    "ordenar_nos_religando": "sort_list",
    "trocar_meios_bytes_e_inverter": "swap_bits",
    "uniao_pela_segunda": "union",
    "procurar_letra_m": "aff_a",
    "procurar_letra_k": "aff_z",
    "contar_sem_espacos": "ft_strlen",
    "trocar_valores": "ft_swap",
    "mostrar_texto_invertido": "rev_print",
    "inverter_trecho": "ft_strrev",
    "recuar_uma_letra": "rotone",
    "quantos_bytes_encaixam": "wdmatch",
    "ler_decimal_um_sinal": "ft_atoi",
    "faixa_par": "ft_range",
    "inteiro_com_sinal_em_texto": "ft_itoa",
    "separar_blocos_de_barra": "ft_split",
    **NOMES_INGLES,
}

SUBSTITUIDOS = {"faixa_par"}

ORDEM_PDF = {
    "C00": (
        "ft_putchar", "ft_print_alphabet", "ft_print_reverse_alphabet",
        "ft_print_numbers", "ft_is_negative", "ft_print_comb",
        "ft_print_comb2", "ft_putnbr", "ft_print_combn",
    ),
    "C01": (
        "ft_ft", "ft_ultimate_ft", "ft_swap", "ft_div_mod",
        "ft_ultimate_div_mod", "ft_putstr", "ft_strlen",
        "ft_rev_int_tab", "ft_sort_int_tab",
    ),
    "C02": (
        "ft_strcpy", "ft_strncpy", "ft_str_is_alpha", "ft_str_is_numeric",
        "ft_str_is_lowercase", "ft_str_is_uppercase", "ft_str_is_printable",
        "ft_strupcase", "ft_strlowcase", "ft_strcapitalize",
        "ft_strlcpy", "ft_putstr_non_printable", "print_memory",
    ),
    "C03": (
        "ft_strcmp", "ft_strncmp", "ft_strcat", "ft_strncat",
        "ft_strstr", "ft_strlcat",
    ),
    "C04": ("ft_atoi", "ft_putnbr_base", "ft_atoi_base"),
    "C05": (
        "ft_iterative_factorial", "ft_recursive_factorial",
        "ft_iterative_power", "ft_recursive_power", "ft_fibonacci",
        "ft_sqrt", "ft_is_prime", "ft_find_next_prime", "ft_ten_queens_puzzle",
    ),
    "C06": (
        "ft_print_program_name", "ft_print_params",
        "ft_rev_params", "ft_sort_params",
    ),
    "C07": (
        "ft_strdup", "ft_range", "ft_ultimate_range",
        "ft_strjoin", "ft_convert_base", "ft_split",
    ),
    "C08": (
        "ft.h", "ft_boolean.h", "ft_abs.h", "ft_point.h",
        "ft_strs_to_tab", "ft_show_tab",
    ),
}

MOVIDOS_MODULO = {
    "ft_putnbr": "C00",
    "print_memory": "C02",
    "ft_convert_base": "C07",
}

MODULOS_EXTRAS_PROPRIOS = {
    "C00": ("wave_line", "two_borders", "repeat_marks"),
    "C01": ("swap_extremes", "reduce_fraction", "shift_array_left", "second_distinct", "max_window_sum"),
    "C02": ("count_words", "count_case_switches", "compress_neighbors", "largest_block"),
    "C03": ("index_after",),
    "C06": (
        "short_label", "between_uppercase", "read_even_positions", "split_commas",
        "sign_ranges", "interleave_strings", "count_matching_signs", "balance_parentheses",
    ),
    "C07": ("copy_without_digits",),
    "C08": ("common_bits", "swap_equal_nibbles"),
    "C12": ("list_sum_until",),
}

DIFICULDADE_FACIL = {
    "ft_putchar", "ft_print_alphabet", "ft_print_reverse_alphabet",
    "ft_print_numbers", "ft_is_negative", "three_line_bars", "draw_stairs",
    "ft_countdown", "maff_alpha", "hello", "only_z", "fizzbuzz", "wave_line",
    "two_borders", "ft_ft", "ft_ultimate_ft", "ft_swap", "ft_div_mod",
    "ft_ultimate_div_mod", "ft_putstr", "ft_strlen", "clamp_value",
    "rotate_three", "swap_extremes", "max", "ft_strcpy", "ft_strncpy",
    "ft_str_is_alpha", "ft_str_is_numeric", "ft_str_is_lowercase",
    "ft_str_is_uppercase", "ft_str_is_printable", "ft_strupcase",
    "ft_strlowcase", "strip_hyphens", "mask_digits", "ft_strrepl",
    "ft_strcmp", "ft_strncmp", "ft_strcat", "ft_strncat", "last_digit",
    "sum_digits", "ft_putnbr", "aff_a", "aff_z", "aff_first_param",
    "aff_last_param", "first_word", "rev_print", "ulstr", "rot13", "rotone",
    "alpha_mirror", "search_and_replace", "ft_print_program_name",
    "ft_print_params", "ft_rev_params", "ft.h", "ft_abs.h", "ft_point.h",
    "point_quadrant", "move_point",
}

DIFICULDADE_AVANCADA = {
    "ft_print_combn", "print_memory", "ft_ten_queens_puzzle",
    "ft_convert_base", "ft_split", "infin_add", "infin_mult", "brainfuck",
    "rpn_calc", "brackets", "ord_alphlong", "str_maxlenoc", "count_island",
    "cycle_detector", "sort_list", "ft_list_remove_if", "max_window_sum",
    "stair_paths", "count_leaves", "sum_tree", "even_report", "sign_panel",
    "ft_strs_to_tab", "ft_show_tab", "ft_atoi_base", "ft_itoa_base",
    "fprime", "flood_fill",
}

ROTULO_DIFICULDADE = {
    "easy": "Fácil",
    "medium": "Médio",
    "hard": "Avançado",
}


def substituir_nome(texto, antigo, novo):
    if not texto or antigo == novo:
        return texto
    return re.sub(rf"\b{re.escape(antigo)}\b", novo, texto)


def dificuldade_de(nome):
    if nome in DIFICULDADE_FACIL:
        return "easy"
    if nome in DIFICULDADE_AVANCADA:
        return "hard"
    return "medium"


def _construir_catalogo():
    gabaritos = Path(__file__).with_name("gabaritos")
    brutos = {**PROPRIOS, **ESTUDO, **BANCO_WEB}
    exercicios = {}
    solucoes = {}
    formatos = {}
    for nome, ex in brutos.items():
        if nome in SUBSTITUIDOS:
            continue
        novo = NOMES_INGLES.get(nome, nome)
        if nome in FORMATOS_DE_TESTE:
            formatos[novo] = FORMATOS_DE_TESTE[nome]
        casos = tuple(
            Caso(
                caso.entrada,
                substituir_nome(caso.saida.decode("utf-8"), nome, novo).encode("utf-8"),
                caso.stdin,
            )
            for caso in ex.casos
        )
        ex = replace(
            ex,
            nome=novo,
            pt=substituir_nome(ex.pt, nome, novo),
            en=substituir_nome(ex.en, nome, novo),
            prototipo=substituir_nome(ex.prototipo, nome, novo),
            corpo_teste=substituir_nome(ex.corpo_teste, nome, novo),
            casos=casos,
        )
        exercicios[novo] = ex
        arquivos = ex.obrigatorios if ex.varios_arquivos else (ex.arquivo,)
        solucoes[novo] = {
            arquivo: (gabaritos / novo / arquivo).read_text(encoding="utf-8")
            for arquivo in arquivos
        }

    grupos = {codigo: [] for codigo, _ in MODULOS.items()}
    pertencentes = set()
    for codigo, oficial in ORDEM_PDF.items():
        for nome in oficial:
            if nome in exercicios and nome not in pertencentes:
                grupos[codigo].append(nome)
                pertencentes.add(nome)
    for codigo in ("C09", "C10", "C11", "C12", "C13"):
        _, nomes = MODULOS[codigo]
        for n in [*nomes, *TEMAS_WEB.get(codigo, ()), *MODULOS_EXTRAS_PROPRIOS.get(codigo, ())]:
            if n in SUBSTITUIDOS:
                continue
            novo = NOMES_INGLES.get(n, n)
            if novo == "count_island":
                continue
            if novo in exercicios and novo not in pertencentes:
                grupos[codigo].append(novo)
                pertencentes.add(novo)

    variados = tuple(
        nome for nome in exercicios
        if nome not in pertencentes
    )

    modulos = []
    modulo_por_exercicio = {}
    for (codigo, (tema_pt, _)), tema_en in zip(MODULOS.items(), TEMAS_EN, strict=True):
        ordenados = tuple(grupos.get(codigo, ()))
        modulos.append((codigo, tema_pt, tema_en, ordenados))
        for item in ordenados:
            modulo_por_exercicio[item] = codigo
    modulos.append(("VARIADOS", "Fora das listas", "Outside the lists", variados))
    for item in variados:
        modulo_por_exercicio[item] = "Fora das listas"

    dificuldades = {nome: dificuldade_de(nome) for nome in exercicios}
    return exercicios, solucoes, modulos, modulo_por_exercicio, dificuldades, formatos


(
    EXERCICIOS_UNIFICADOS,
    SOLUCOES_UNIFICADAS,
    MODULOS_UNIFICADOS,
    MODULO_DO_EXERCICIO,
    DIFICULDADES_UNIFICADAS,
    FORMATOS_UNIFICADOS,
) = _construir_catalogo()


def comando_compilacao_exercicio(exercicio):
    comando = "cc -Wall -Wextra -Werror"
    if exercicio.prototipo:
        return f"{comando} -c {exercicio.arquivo}"
    arquivos = (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios
    fontes = [nome for nome in arquivos if nome.endswith(".c")]
    if not fontes:
        cabecalhos = " ".join(arquivos)
        return f"{comando} -fsyntax-only {cabecalhos}"
    return f"{comando} {' '.join(fontes)} -o {exercicio.nome}"


def _saida_exemplo(dados, pt):
    if not dados:
        return "(sem saída)" if pt else "(no output)"
    saida = dados.decode("utf-8", "replace")
    primeiras_linhas = "".join(saida.splitlines(keepends=True)[:15])[:240]
    visivel = primeiras_linhas.replace("\n", "$\n").rstrip("\n")
    if len(primeiras_linhas) < len(saida):
        visivel += "\n[continua]" if pt else "\n[continues]"
    return visivel


def formatar_subject(exercicio, idioma="pt", *, no_terminal=False, treino=False):
    pt = idioma == "pt"
    regras = exercicio.pt if pt else exercicio.en
    arquivos = (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios
    permitidas = ", ".join(exercicio.permitidas) or ("nenhuma" if pt else "none")
    rotulos = (
        ("Nome do exercício", "Arquivos esperados", "Funções externas permitidas")
        if treino and pt else ("Assignment name", "Expected files", "Allowed functions")
    )
    linhas = [
        *(f"{rotulo:<17}: {valor}" for rotulo, valor in zip(rotulos, (
            exercicio.nome, ", ".join(arquivos), permitidas,
        ))),
        "-" * 80,
        "",
        regras,
    ]
    if exercicio.anexo:
        rotulo_anexo = "Cabeçalho fornecido" if pt else "Provided header"
        linhas += ["", f"{rotulo_anexo}: {exercicio.anexo[0]}"]
    if exercicio.prototipo:
        titulo_proto = (
            "Sua função deve ser declarada da seguinte forma:" if pt
            else "Your function must be declared as follows:"
        )
        linhas += ["", titulo_proto, "", f"{exercicio.prototipo};"]
    if exercicio.casos:
        linhas += ["", "Exemplos:" if pt else "Examples:", ""]
        formato = FORMATOS_UNIFICADOS.get(exercicio.nome) or FORMATOS_DE_TESTE.get(exercicio.nome.removeprefix("ft_"))
        if formato:
            linhas += [formato[0 if pt else 1], ""]
        exemplos = exercicio.casos[:3]
        usa_shell = not exercicio.prototipo and not exercicio.varios_arquivos
        if treino and usa_shell and any(caso.stdin is None for caso in exemplos):
            linhas += [("Em cat -e, $ marca o fim de uma linha com quebra." if pt
                       else "In cat -e, $ marks a line ending with a newline."), ""]
        for caso in exemplos:
            if usa_shell and caso.stdin is None:
                cmd = shlex.join((f"./{exercicio.nome}", *caso.entrada))
                linhas += [f"$> {cmd} | cat -e", _saida_exemplo(caso.saida, pt), ""]
            else:
                entrada = ", ".join(esperado_visivel(x.encode("utf-8")) for x in caso.entrada)
                if exercicio.prototipo:
                    in_lbl = "Valores de teste" if pt else "Test values"
                    out_lbl = "Resultado observado" if pt else "Observed result"
                else:
                    in_lbl = "Argumentos" if pt else "Arguments"
                    out_lbl = "Saída" if pt else "Output"
                sem = "sem argumentos" if pt else "no arguments"
                linhas.append(f"{in_lbl}: {entrada or sem}")
                if caso.stdin is not None:
                    rotulo = "Entrada padrão (stdin)" if pt else "Standard input (stdin)"
                    linhas.append(f"{rotulo}: {esperado_visivel(caso.stdin)}")
                linhas += [f"{out_lbl}: {esperado_visivel(caso.saida)}", ""]
        if usa_shell and all(c.stdin is None for c in exemplos):
            linhas[-1] = "$>"
    if no_terminal:
        somente_h = exercicio.varios_arquivos and not exercicio.prototipo and all(a.endswith(".h") for a in arquivos)
        if exercicio.prototipo:
            tipo = "Entrega de função. Não inclua main."
        elif somente_h:
            tipo = "Entrega de cabeçalho (.h). Não inclua main."
        else:
            tipo = "Entrega de programa. Inclua main."
        dificuldade = ROTULO_DIFICULDADE.get(DIFICULDADES_UNIFICADAS.get(exercicio.nome, "medium"), "Médio")
        modulo = MODULO_DO_EXERCICIO.get(exercicio.nome, "—")
        linhas += [
            "",
            SEPARADOR_TEXTO,
            f"Módulo: {modulo} · Dificuldade: {dificuldade}",
            tipo,
            f"Pasta de entrega: rendu/{exercicio.nome}/",
            f"Compilação local: {comando_compilacao_exercicio(exercicio)}",
        ]
    return "\n".join(linhas) + "\n"
