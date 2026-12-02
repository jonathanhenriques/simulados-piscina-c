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
BANCO_POR_DIFICULDADE = {"easy": _FACEIS, "medium": _MEDIOS, "hard": _AVANCADOS}
FAIXAS_PROVA = (("easy", 3), ("medium", 4), ("hard", 3))
_GRUPOS_PROVA = tuple(
    " ".join(BANCO_POR_DIFICULDADE[dificuldade])
    for dificuldade, quantidade in FAIXAS_PROVA
    for _ in range(quantidade)
)

# Faixas do treino tradicional, na ordem em que os níveis aparecem no sorteio.
DIFICULDADES_TERMINAL = ("Fácil",) * 5 + ("Médio",) * 4 + ("Avançado",)
GRUPOS_TERMINAL = (
    *_fatiar(_FACEIS, 5),
    *_fatiar(_MEDIOS, 4),
    " ".join(_AVANCADOS),
)

PROVA_LOCAL = ("Prova de C", 300, 10, _GRUPOS_PROVA)
TREINO_LIVRE = ("Treino de C", None, 0, GRUPOS_TERMINAL)
