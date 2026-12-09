"""Publica o mesmo catálogo de autoria do Mergulho C nas duas versões."""
from dataclasses import replace
from pathlib import Path
import re
import shlex

from .banco import BANCO as PROPRIOS, Caso, FORMATOS_DE_TESTE
from .corretor import SEPARADOR_TEXTO, esperado_visivel
from .modelos import COLECOES, LISTAS
from .provas42 import integrar_exames, EXAME_POR_EXERCICIO, rotulo_estilo_exame
from .listas42 import ENTREGAS_42, LISTAS_42
from .modulos import BANCO as ESTUDO, EXTRAS_POR_TEMA, TEMAS_AUTORAIS
from .novos_desafios import DESAFIOS_NOVOS, DIFICULDADES_NOVAS
from .primeiros_exercicios import BANCO_CABECALHOS
from .titulos import TITULOS_PT, nome_exibido


NOMES_INGLES = {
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
    "duplicar_invertido": "reverse_copy",
    "faixa_par": "even_range",
    "juntar_limitado": "join_within_capacity",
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

RENOMEADOS = NOMES_INGLES

# Um laço simples ou operações diretas sobre os parâmetros e os dados recebidos.
DIFICULDADE_FACIL = {
    "beacon_line", "three_line_bars", "wave_line",
    "arg_initials", "draw_meter", "last_digit", "mask_digits",
    "list_count_even", "order_two_bounds", "print_double_band", "print_gate",
    "print_signal_panel", "record_bounds", "short_label",
    "find_letter", "print_first_word", "print_literal_a", "show_first_argument", "show_last_argument",
    "alternate_alphabet_case", "decimal_countdown", "show_decimal_digits",
}
DIFICULDADE_AVANCADA = {
    "max_window_sum", "stair_paths", "count_leaves", "sum_tree", "even_report", "sign_panel",
    "even_range", "copy_without_digits", "join_within_capacity", "count_with_filter",
}
ROTULO_DIFICULDADE = {"easy": "Fácil", "medium": "Médio", "hard": "Difícil"}

MODELOS = tuple((lista.codigo, tuple(lista.exercicios)) for lista in LISTAS)
NUMERO_MODELO = {
    nome: (i % (len(grupo) // 2), i >= len(grupo) // 2)
    for _, grupo in MODELOS for i, nome in enumerate(grupo)
}


def substituir_nome(texto, antigo, novo):
    return re.sub(rf"\b{re.escape(antigo)}\b", novo, texto) if antigo != novo else texto


def dificuldade_de(nome):
    if nome in DIFICULDADE_FACIL:
        return "easy"
    if nome in DIFICULDADE_AVANCADA:
        return "hard"
    nivel = DIFICULDADES_NOVAS.get(nome, "medium")
    return "medium" if nivel == "easy" else nivel


def _construir_catalogo():
    gabaritos = Path(__file__).with_name("gabaritos")
    exercicios, solucoes, formatos = {}, {}, {}
    for nome, ex in {**PROPRIOS, **ESTUDO, **BANCO_CABECALHOS, **DESAFIOS_NOVOS}.items():
        novo = NOMES_INGLES.get(nome, nome)
        if nome in FORMATOS_DE_TESTE:
            formatos[novo] = FORMATOS_DE_TESTE[nome]
        casos = tuple(
            Caso(caso.entrada, substituir_nome(caso.saida.decode("utf-8"), nome, novo).encode("utf-8"), caso.stdin)
            for caso in ex.casos
        )
        ex = replace(ex, nome=novo, pt=substituir_nome(ex.pt, nome, novo), en=substituir_nome(ex.en, nome, novo),
                     prototipo=substituir_nome(ex.prototipo, nome, novo),
                     corpo_teste=substituir_nome(ex.corpo_teste, nome, novo), casos=casos)
        exercicios[novo] = ex
        arquivos = ex.obrigatorios if ex.varios_arquivos else (ex.arquivo,)
        solucoes[novo] = {arquivo: (gabaritos / novo / arquivo).read_text(encoding="utf-8") for arquivo in arquivos}

    modulos = [
        (f"C{i:02d}", pt, en, nomes)
        for i, (pt, en, nomes) in enumerate(TEMAS_AUTORAIS)
    ]
    extras = tuple(nome for grupo in EXTRAS_POR_TEMA.values() for nome in grupo)
    modulos.append(("VARIADOS", "Fora dos temas", "Beyond the topics", extras))
    modulo_por_exercicio = {nome: pt for _, pt, _, grupo in modulos for nome in grupo}
    total = sum(len(grupo) for _, _, _, grupo in modulos)
    if set(exercicios) != set(modulo_por_exercicio) or len(exercicios) != total:
        faltam = set(exercicios) ^ set(modulo_por_exercicio)
        raise ValueError(f"Catálogo e temas divergentes ou com nomes repetidos: {sorted(faltam)}")
    diferenca_titulos = set(exercicios) ^ set(TITULOS_PT)
    if diferenca_titulos:
        raise ValueError(f"Catálogo e títulos divergentes: {sorted(diferenca_titulos)}")
    dificuldades = {nome: dificuldade_de(nome) for nome in exercicios}
    for lista in (*COLECOES, *LISTAS_42):
        for nome, ex in lista.exercicios.items():
            if nome in exercicios:
                raise ValueError(f"Exercício duplicado: {nome}")
            exercicios[nome] = ex
            solucoes[nome] = lista.solucoes[nome]
            modulo_por_exercicio[nome] = (", ".join(ENTREGAS_42[nome]) if nome in ENTREGAS_42 else
                                         f"Modelo lista {lista.codigo}" if lista in LISTAS else lista.codigo)
            dificuldades[nome] = lista.niveis[nome]
    integrar_exames(exercicios, solucoes, dificuldades, modulo_por_exercicio)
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
    arquivos = (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios
    fontes = [nome for nome in arquivos if nome.endswith(".c")]
    if exercicio.prototipo:
        return f"{comando} -c {' '.join(fontes)}"
    if not fontes:
        cabecalhos = " ".join(arquivos)
        return f"{comando} -fsyntax-only {cabecalhos}"
    executavel = Path(exercicio.argv0).name if exercicio.argv0 else exercicio.nome
    return f"{comando} {' '.join(fontes)} -o {executavel}"


def formatar_subject(exercicio, idioma="pt", *, no_terminal=False, treino=False, titulo=None, formato=None):
    pt = idioma == "pt"
    regras = exercicio.pt if pt else exercicio.en
    arquivos = (exercicio.arquivo,) if exercicio.arquivo else exercicio.obrigatorios
    permitidas = ", ".join(exercicio.permitidas) or ("nenhuma" if pt else "none")
    rotulos = (
        ("Exercício", "Arquivos da entrega", "Funções externas permitidas")
        if pt else ("Exercise", "Submission files", "Allowed external functions")
    )
    titulo = titulo or nome_exibido(exercicio.nome)
    if exercicio.nome in NUMERO_MODELO:
        numero, variante = NUMERO_MODELO[exercicio.nome]
        prefixo_variante = ("Variação · " if pt else "Variation · ") if variante else ""
        titulo = f"{numero:02d} · {prefixo_variante}{titulo}"
    linhas = [
        f"** {rotulos[0]}: {titulo} **",
        f"||| {rotulos[1]}: {', '.join(arquivos)}",
        f"||| {rotulos[2]}: {permitidas}",
    ]
    nivel = EXAME_POR_EXERCICIO.get(exercicio.nome)
    if nivel is not None:
        linhas.append(f"||| {rotulo_estilo_exame(nivel, idioma)}")
    if exercicio.nome in ENTREGAS_42:
        rotulo_lista = "Entrega na 42" if pt else "42 turn-in directory"
        linhas.append(f"||| {rotulo_lista}: {', '.join(ENTREGAS_42[exercicio.nome])}")
    if exercicio.anexo:
        rotulo_anexo = "Cabeçalho fornecido" if pt else "Provided header"
        linhas.append(f"||| {rotulo_anexo}: {exercicio.anexo[0]}")
    linhas += ["", SEPARADOR_TEXTO, "** Enunciado **" if pt else "** Instructions **", "", regras]
    if exercicio.prototipo:
        titulo_proto = (
            "Sua função deve ser declarada da seguinte forma:" if pt
            else "Your function must be declared as follows:"
        )
        linhas += ["", SEPARADOR_TEXTO, "** Protótipo **" if pt else "** Prototype **", "",
                   titulo_proto, f"{exercicio.prototipo};"]
    if exercicio.casos:
        linhas += ["", SEPARADOR_TEXTO, "** Exemplos: **" if pt else "** Examples: **", ""]
        formato = formato or FORMATOS_UNIFICADOS.get(exercicio.nome) or FORMATOS_DE_TESTE.get(exercicio.nome.removeprefix("ft_"))
        if formato:
            linhas += [formato[0 if pt else 1], ""]
        exemplos = exercicio.casos[:3]
        if treino:
            linhas += [(
                "Nos exemplos, \\n indica uma quebra de linha."
                if pt else "In the examples, \\n represents a newline."
            ), ""]
        for numero, caso in enumerate(exemplos, 1):
            entrada = ", ".join(esperado_visivel(x.encode("utf-8")) for x in caso.entrada)
            if exercicio.prototipo:
                in_lbl = "Valores de teste" if pt else "Test values"
                out_lbl = "Resultado observado" if pt else "Observed result"
            else:
                in_lbl = "Argumentos" if pt else "Arguments"
                out_lbl = "Saída" if pt else "Output"
            sem = "sem argumentos" if pt else "no arguments"
            linhas.append(f"||| {'Exemplo' if pt else 'Example'} {numero}")
            linhas.append(f"{in_lbl}: {entrada or sem}")
            if not exercicio.prototipo and (exercicio.argv0 or any(a.endswith(".c") for a in arquivos)):
                cmd = shlex.join((caso.argv0 or exercicio.argv0 or f"./{exercicio.nome}", *caso.entrada))
                linhas.append(f"$ {cmd}")
            if caso.stdin is not None:
                rotulo = "Entrada padrão (stdin)" if pt else "Standard input (stdin)"
                linhas.append(f"{rotulo}: {esperado_visivel(caso.stdin)}")
            for arquivo, conteudo in caso.arquivos:
                rotulo = "Arquivo de teste" if pt else "Test file"
                linhas.append(f"{rotulo} · {arquivo}: {esperado_visivel(conteudo.encode())}")
            linhas += [f"{out_lbl}: {esperado_visivel(caso.saida)}", ""]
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
