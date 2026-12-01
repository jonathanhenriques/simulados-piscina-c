"""Distribuição dos exercícios por módulo e por nível de prova."""
from .banco import BANCO as PROPRIOS
from .modulos import BANCO as ESTUDO, MODULOS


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
