"""Variações autorais para treino web, organizadas por domínio."""
import json
from pathlib import Path
from textwrap import dedent

from .banco import Caso, Exercicio, funcao, programa

BANCO_WEB = {}
TEMAS_WEB = {}
COBERTURA = {
    "ft_strdup": "duplicar_invertido",
    "ft_strlcat": "juntar_limitado",
}


def registrar(origens, tema, nome):
    for origem in origens:
        if origem in COBERTURA:
            raise ValueError(f"Exercício de referência repetido: {origem}")
        COBERTURA[origem] = nome
    TEMAS_WEB.setdefault(tema, []).append(nome)


def func(origem, tema, nome, pt, en, assinatura, driver, casos, *,
         permitidas=(), anexo=None, preludio=""):
    prototipo = assinatura.format(nome=nome)
    funcao(nome, pt, en, prototipo, driver.replace("@", nome), casos,
           banco=BANCO_WEB, permitidas=permitidas, anexo=anexo, preludio=preludio)
    registrar((origem,) if origem else (), tema, nome)


def cabecalho_ex(tema, nome, pt, en, casos, driver, *, permitidas=()):
    BANCO_WEB[nome] = Exercicio(
        nome=nome, pt=pt, en=en, permitidas=permitidas,
        casos=tuple(Caso(tuple(e), s.encode("utf-8")) for e, s in casos),
        corpo_teste=dedent(driver).strip() + "\n",
        varios_arquivos=True, obrigatorios=(nome,),
    )
    registrar((), tema, nome)


def prog(origens, tema, nome, pt, en, casos, *, permitidas=("write",)):
    programa(nome, pt, en, casos, banco=BANCO_WEB, permitidas=permitidas)
    registrar(origens.split(), tema, nome)


def texto(origens, nome, pt, en, casos, *, permitidas=("write",)):
    """Programas de um argumento que terminam a saída com uma quebra."""
    regras_pt = " Receba um argumento e termine com quebra de linha. Com outra quantidade, escreva só a quebra."
    regras_en = " Read one argument and end with a newline. With any other count, write only the newline."
    prog(origens, "C06", nome, pt + regras_pt, en + regras_en,
         [(args, saida + "\n") for args, saida in casos] + [((), "\n"), (("a", "b"), "\n")],
         permitidas=permitidas)


for row in json.loads(Path(__file__).with_name("desafios_reaproveitados.json").read_text(encoding="utf-8")):
    nome = row["nome"]
    if row["prototipo"]:
        funcao(nome, row["pt"], row["en"], row["prototipo"], row["driver"], row["casos"],
               banco=BANCO_WEB, permitidas=tuple(row["permitidas"]))
    else:
        programa(nome, row["pt"], row["en"], row["casos"],
                 banco=BANCO_WEB, permitidas=tuple(row["permitidas"]))
    registrar(row["origens"], row["tema"], nome)


prog("hello", "C00", "hello",
     "Escreva Bem-vindo, C! e uma quebra de linha.", "Write Bem-vindo, C! and a newline.",
     [((), "Bem-vindo, C!\n")])
prog("only_z", "C00", "so_y",
     "Escreva a letra y minúscula e uma quebra de linha.", "Write a lowercase y and a newline.",
     [((), "y\n")])

prog("aff_first_param", "C06", "mostrar_primeiro_rotulo",
     "Se houver argumentos, escreva o primeiro entre colchetes. Termine com uma quebra de linha, inclusive sem argumentos.",
     "If arguments are present, write the first inside square brackets. End with a newline, even with no arguments.",
     [((), "\n"), (("sol", "lua"), "[sol]\n"), (("",), "[]\n")])

texto("alpha_mirror", "espelho_das_minusculas",
      "Espelhe somente as letras ASCII minúsculas no alfabeto, de modo que a vire z e b vire y. Preserve os outros bytes.",
      "Mirror only ASCII lowercase letters across the alphabet, so a becomes z and b becomes y. Preserve other bytes.",
      [(("abZ-9",), "zyZ-9"), (("mno",), "nml"), (("",), "")])

for origem, nome, passo, dado, saida in (
    ("rot13", "rot13", 13, "Nop Kl-m!", "Abc Xy-z!"),
    ("rotone", "rotone", 1, "abZ Y-9", "bcA Z-9"),
):
    direcao = "Avance uma posição" if passo == 1 else f"Avance {passo} posições"
    english = "Shift forward by one position" if passo == 1 else f"Shift forward by {passo} positions"
    texto(origem, nome, direcao + " no alfabeto ASCII, com retorno circular e preservação da caixa. Copie os demais bytes.",
          english + " within the ASCII alphabet, wrapping around and preserving case. Copy other bytes.",
          [((dado,), saida), (("",), "")])

texto("camel_to_snake", "camel_to_snake",
      "Converta um argumento em lowerCamelCase para snake_case. Substitua cada maiúscula por um sublinhado seguido da minúscula correspondente.",
      "Convert a lowerCamelCase argument to snake_case. Replace each uppercase letter with an underscore and the corresponding lowercase letter.",
      [(("meuMapaC",), "meu_mapa_c"), (("rio",), "rio"), (("",), "")])

texto("snake_to_camel", "snake_to_camel",
      "Converta snake_case para lowerCamelCase. Os sublinhados separam palavras não vazias de letras ASCII minúsculas.",
      "Convert snake_case to lowerCamelCase. Underscores separate nonempty words of lowercase ASCII letters.",
      [(("dia_de_sol",), "diaDeSol"), (("rio",), "rio"), (("",), "")])

for origem, nome, separador, desc, en, esperado in (
    ("epur_str", "juntar_palavras_com_barra", "|", "uma barra vertical", "a vertical bar", "lua|e|sol"),
    ("expand_str", "separar_palavras_com_pontos", "..", "dois pontos consecutivos", "two consecutive periods", "lua..e..sol"),
):
    texto(origem, nome,
          f"Separe as palavras com {desc}. Espaços e tabulações delimitam palavras. Omita os delimitadores nas extremidades.",
          f"Join words with {en}. Spaces and tabs delimit words. Omit leading and trailing delimiters.",
          [(("  lua\t e  sol\t",), esperado), (("  ",), ""), (("lua",), "lua")])

texto("last_word", "last_word",
      "Encontre a última palavra, delimitada por espaço ou tabulação, e escreva-a. Sem palavras, escreva só a quebra.",
      "Find the last word, delimited by spaces or tabs, and print it. With no words, write only the newline.",
      [(("  sol\t lua  ",), "lua"), ((" rio ",), "rio"), (("\t ",), "")])

texto("repeat_alpha", "repetir_letras_de_dois_em_dois",
      "Repita cada letra ASCII metade de sua posição no alfabeto, arredondando para cima. Preserve a caixa e copie os outros bytes uma vez.",
      "Repeat each ASCII letter half its alphabet position, rounded up. Preserve case and copy other bytes once.",
      [(("aBc!",), "aBcc!"), (("e-Z",), "eee-ZZZZZZZZZZZZZ"), (("",), "")])

texto("biggest_pal", "biggest_pal",
      "Mostre o trecho contíguo mais longo que seja um palíndromo. Em empate, use o que começa primeiro. A entrada contém até 100 letras ASCII minúsculas.",
      "Print the longest contiguous palindrome. Choose the earliest start on ties. Input contains up to 100 lowercase ASCII letters.",
      [(("abaeae",), "aba"), (("cabacdd",), "cabac"), (("xy",), "x"), (("",), "")])

texto("count_alpha", "count_alpha",
      "Conte letras ASCII ignorando a caixa. Mostre só as presentes, em ordem alfabética, como a:2,b:1, sem espaços.",
      "Count ASCII letters ignoring case. Print only present letters, in alphabetical order, like a:2,b:1, without spaces.",
      [(("Ba-naNa!",), "a:3,b:1,n:2"), (("ZZx",), "x:1,z:2"), (("12",), "")],
      permitidas=("write",))

for origem, nome, ultimo in (
    ("str_capitalizer", "inicial_de_cada_trecho", False),
    ("rstr_capitalizer", "final_de_cada_trecho", True),
):
    direcao = "última" if ultimo else "primeira"
    english = "last" if ultimo else "first"
    texto(origem, nome,
          f"Use | para separar trechos. Deixe em maiúscula a letra da {direcao} posição de cada trecho e em minúsculas as demais letras. Preserve outros bytes.",
          f"Use | to separate segments. Uppercase the letter at the {english} position of each segment and lowercase the other letters. Preserve other bytes.",
          [(("luA|DIA||RiO",), "luA|diA||riO" if ultimo else "Lua|Dia||Rio"), (("",), "")])

for origem, nome, ordem, saida in (
    ("rev_wstr", "palavras_do_fim_ao_inicio", "reversa", "mar/lua/sol"),
    ("rostring", "rotacionar_palavras_a_direita", "girada à direita", "mar/sol/lua"),
    ("ord_alphlong", "ordenar_palavras_por_tamanho", "por tamanho decrescente, mantendo a ordem inicial em empates", "lua/mar/sol"),
):
    if nome == "ordenar_palavras_por_tamanho":
        exemplo = ("lua m mar sol", "lua/mar/sol/m")
        extra_en = "in decreasing order of length, preserving input order on ties"
    else:
        exemplo = ("  sol\tlua  mar ", saida)
        extra_en = "in reverse order" if nome == "palavras_do_fim_ao_inicio" else "rotated one position to the right"
    texto(origem, nome,
          f"Mostre até 64 palavras em ordem {ordem}, separadas por /. Espaço e tabulação delimitam palavras.",
          f"Print up to 64 words {extra_en}, separated by /. Spaces and tabs delimit words.",
          [((exemplo[0],), exemplo[1]), (("sol",), "sol"), (("  ",), "")])

prog("hidenp", "C06", "prefixo_em_subsequencia",
     "Receba dois textos. Busque os bytes iniciais do primeiro no segundo, na mesma ordem e com intervalos permitidos. "
     "Mostre SIM se todos encaixarem ou NAO se algum faltar. Termine com quebra de linha. Sem dois argumentos, mostre só a quebra.",
     "Read two strings. Match the initial bytes of the first in the second, in order, allowing gaps. "
     "Print SIM when all match, or NAO otherwise. End with a newline. Without two arguments, write only the newline.",
     [(("abc", "axbxc"), "SIM\n"), (("abcd", "xba-c"), "NAO\n"), (("", ""), "SIM\n"), ((), "\n")],
     permitidas=("write",))

prog("wdmatch", "C06", "wdmatch",
     "Receba dois textos. Verifique se é possível escrever o primeiro texto com os caracteres do segundo, respeitando a ordem em que aparecem no segundo. Se for possível, escreva o primeiro texto seguido de quebra de linha; caso contrário, ou sem dois argumentos, não escreva nada.",
     "Read two strings and check whether it is possible to write the first string with characters from the second, respecting their order in the second string. If possible, display the first string followed by a newline; otherwise, or without two arguments, display nothing.",
     [(("faya", "fgvvfdxcacpolhyghbreda"), "faya\n"), (("faya", "fgvvfdxcacpolhyghbred"), ""),
      (("quarante deux", "qfqfsudf arzgsayns tsregfdgs sjytdekuoixq "), "quarante deux\n"),
      (("error", "rrerrrfiiljdfxjyuifrrvcoojh"), ""), ((), "")])

for origem, nome, ambos in (
    ("inter", "inter", True),
    ("union", "union", False),
):
    ordem = "do primeiro texto" if ambos else "do primeiro texto seguido do segundo"
    en_ordem = "of the first string" if ambos else "of the first string followed by the second"
    prog(origem, "C06", nome,
         f"Receba dois textos ASCII. Mostre uma vez cada byte presente em {'ambos' if ambos else 'pelo menos um'}. Use a ordem {ordem}. Termine com quebra de linha.",
         f"Read two ASCII strings. Print each byte appearing in {'both' if ambos else 'either'} once. Use the order {en_ordem}. End with a newline.",
         [(("padinton", "paqefwtdjetyiytjneytjoeyjnejeyj"), "padinto\n" if ambos else "padintoqefwjy\n"),
          (("aabc", "dbbaa"), "ab\n" if ambos else "abcd\n"), (("", "x"), "\n" if ambos else "x\n"), ((), "\n")])

prog("brackets", "C06", "brackets",
     "Para cada argumento de até 200 bytes, escreva ok ou erro em uma linha. Verifique o encaixe de (), [] e <> e ignore os outros bytes.",
     "For each argument of up to 200 bytes, write ok or erro on its own line. Check the nesting of (), [] and <> and ignore other bytes.",
     [(("([<>])", "([)]", "<abc]", ""), "ok\nerro\nerro\nok\n"), ((), "")])

for origem, nome, pt, en, exemplos in (
    ("ft_rev_params", "argumentos_de_tras_para_frente",
     "Mostre os argumentos em ordem inversa, com o prefixo # em cada linha.",
     "Print the arguments in reverse order with a # prefix on each line.",
     [(("sol", "", "mar"), "#mar\n#\n#sol\n"), ((), "")]),
    ("ft_sort_params", "argumentos_em_ordem_decrescente",
     "Mostre os argumentos em ordem ASCII decrescente, um por linha, prefixados por #.",
     "Print the arguments in descending ASCII order, one per line with a # prefix.",
     [(("z", "a", "B", "", "a"), "#z\n#a\n#a\n#B\n#\n"), ((), "")]),
):
    prog(origem, "C06", nome, pt, en, exemplos,
         permitidas=("write",))

prog("paramsum", "C06", "contar_argumentos_nao_vazios",
     "Mostre quantos argumentos têm pelo menos um byte, seguidos de uma quebra de linha.",
     "Print the number of nonempty arguments followed by a newline.",
     [(("rio", "", " "), "2\n"), (("", ""), "0\n"), ((), "0\n")],
     permitidas=("write",))

prog("fizzbuzz", "C00", "fizzbuzz",
     "Escreva os números de 1 a 100, um por linha. Substitua os múltiplos de 3 por fizz, os de 5 por buzz e os de ambos por fizzbuzz.",
     "Print the numbers 1 through 100, one per line. Replace multiples of 3 with fizz, multiples of 5 with buzz, and multiples of both with fizzbuzz.",
     [((), "".join((("fizz" if n % 3 == 0 else "") + ("buzz" if n % 5 == 0 else "") or str(n)) + "\n"
                   for n in range(1, 101)))],
     permitidas=("write",))


func("ft_str_is_printable", "C02", "ascii_visivel",
     "Retorne 1 se todos os bytes estiverem entre ! e ~, inclusive. O espaço comum é inválido e a string vazia é válida.",
     "Return 1 if all bytes are between ! and ~ inclusive. Spaces are invalid and the empty string is valid.",
     "int {nome}(const char *texto)", 'printf("%d", @(argv[1]));',
     [(("A~!",), "1"), (("a b",), "0"), (("\t",), "0"), (("",), "1")])

func("ft_strrev", "C02", "ft_strrev",
     "Inverta uma string no próprio vetor e retorne o ponteiro original.",
     "Reverse a string in place and return it.",
     "char *{nome}(char *str)", 'printf("%s", @(argv[1]));',
     [(("abcdef",), "fedcba"), (("lua",), "aul"), (("x",), "x"), (("",), "")])

for origem, nome, aceita in (
    ("ft_strcspn", "antes_dos_separadores", False),
    ("ft_strspn", "prefixo_dos_permitidos", True),
    ("ft_strpbrk", "indice_de_qualquer_byte", False),
):
    indice = origem == "ft_strpbrk"
    if indice:
        pt = "Retorne o índice, a partir de zero, do primeiro byte de texto presente em conjunto. Retorne -1 se nenhum aparecer."
        en = "Return the zero-based index of the first byte of texto found in conjunto, or -1 when none matches."
        casos = [(("rio-lua", "l-"), "3"), (("rio", "xz"), "-1"), (("", "a"), "-1")]
    elif aceita:
        pt = "Retorne o comprimento do prefixo composto apenas por bytes do conjunto. Espaços interrompem o prefixo mesmo se estiverem no conjunto."
        en = "Return the length of the prefix containing only bytes from conjunto. A space ends the prefix even when present in conjunto."
        casos = [(("aba tra", "ab "), "3"), (("sol", "xyz"), "0"), (("lua", "aul"), "3")]
    else:
        pt = "Conte quantos bytes iniciais vêm antes do primeiro membro do conjunto ou de uma barra vertical. Se nenhum aparecer, retorne o tamanho do texto."
        en = "Count initial bytes before the first member of conjunto or a vertical bar. Return the string length if neither is present."
        casos = [(("abc|def", "xy"), "3"), (("abc-def", "-"), "3"), (("x", ""), "1"), (("", ""), "0")]
    func(origem, "C03", nome, pt, en, "int {nome}(const char *texto, const char *conjunto)",
         'printf("%d", @(argv[1], argv[2]));', casos)

func("ft_strstr", "C03", "indice_do_texto",
     "Ache a primeira ocorrência contígua de busca em texto. Retorne o índice inicial ou -1. Uma busca vazia tem índice 0.",
     "Find the first contiguous occurrence of busca in texto. Return its starting index or -1. An empty needle has index 0.",
     "int {nome}(const char *texto, const char *busca)", 'printf("%d", @(argv[1], argv[2]));',
     [(("bananada", "ana"), "1"), (("mar", "rio"), "-1"), (("sol", ""), "0"), (("", "sol"), "-1")])

func("ft_strncmp", "C03", "comparar_prefixos_limitados",
     "Compare até n bytes de cada texto, parando nos terminadores. Retorne -1, 0 ou 1 conforme a ordem dos bytes.",
     "Compare up to n bytes of each string, stopping at the null terminators. Return -1, 0 or 1 according to byte order.",
     "int {nome}(const char *a, const char *b, unsigned n)", 'printf("%d", @(argv[1], argv[2], (unsigned)atoi(argv[3])));',
     [(("lua", "luz", "2"), "0"), (("lua", "luz", "3"), "-1"), (("sol", "so", "8"), "1"), (("z", "a", "0"), "0")])

numero = 'printf("%d", @(atoi(argv[1])));'

func("ft_find_next_prime", "C05", "primo_seguinte_estrito",
     "Retorne o menor primo estritamente superior a n. Nos testes, n não passa de 100000.",
     "Return the smallest prime strictly greater than n. Test inputs are at most 100000.",
     "int {nome}(int n)", numero, [(("-8",), "2"), (("7",), "11"), (("8",), "11"), (("100",), "101")])

func("add_prime_sum", "C05", "somar_primos_no_intervalo",
     "Some os primos no intervalo fechado de a até b. Um intervalo invertido produz 0. Os limites são no máximo 10000.",
     "Sum the primes in the inclusive interval from a to b. A reversed interval gives 0. Bounds are at most 10000.",
     "int {nome}(int a, int b)", 'printf("%d", @(atoi(argv[1]), atoi(argv[2])));',
     [(("4", "11"), "23"), (("2", "2"), "2"), (("10", "3"), "0"), (("-8", "1"), "0")])


func("lcm", "C05", "lcm",
     "Retorne o menor múltiplo comum positivo de a e b. Se um dos valores for zero, retorne 0. O resultado cabe em unsigned.",
     "Return the least positive common multiple of a and b. Return 0 if either value is zero. The result fits in unsigned.",
     "unsigned {nome}(unsigned a, unsigned b)",
     'printf("%u", @((unsigned)strtoul(argv[1], 0, 10), (unsigned)strtoul(argv[2], 0, 10)));',
     [(("4", "6"), "12"), (("3", "5"), "15"), (("0", "5"), "0"), (("1", "1"), "1")])

func("pgcd", "C05", "pgcd",
     "Retorne o maior divisor comum de três unsigned. Considere que o mdc de dois zeros é zero.",
     "Return the greatest common divisor of three unsigned integers. Define the GCD of two zeroes as zero.",
     "unsigned {nome}(unsigned a, unsigned b, unsigned c)",
     'printf("%u", @((unsigned)atoi(argv[1]), (unsigned)atoi(argv[2]), (unsigned)atoi(argv[3])));',
     [(("24", "36", "60"), "12"), (("0", "15", "5"), "5"), (("0", "0", "0"), "0")])

func("is_power_of_2", "C08", "is_power_of_2",
     "Retorne 1 se valor for uma potência de 2 e 0 caso contrário. Considere 1 uma potência de 2.",
     "Return 1 when valor is a power of two and 0 otherwise. Treat 1 as a power of two.",
     "int {nome}(unsigned valor)", 'printf("%d", @((unsigned)strtoul(argv[1], 0, 10)));',
     [(("16",), "1"), (("1",), "1"), (("0",), "0"), (("6",), "0"), (("2147483648",), "1")])

prog("fprime", "C05", "fatores_em_ordem_descendente",
     "Receba um inteiro entre 1 e 10000 e mostre seus fatores primos do maior ao menor separados por x. Para 1, mostre 1. Termine com quebra de linha. Sem um argumento, escreva só a quebra.",
     "Read an integer from 1 to 10000 and print its prime factors from largest to smallest separated by x. Print 1 for 1. End with a newline. Without one argument, write only the newline.",
     [(("60",), "5x3x2x2\n"), (("1",), "1\n"), (("17",), "17\n"), ((), "\n")],
     permitidas=("write",))

prog("do_op", "C06", "operar_com_palavras",
     "Receba dois inteiros e, entre eles, uma operação soma, sub, mult, div ou resto. Mostre o resultado inteiro com quebra de linha. Para operação desconhecida, divisor zero ou quantidade incorreta, mostre erro. Os valores e resultados válidos cabem em int.",
     "Read two integers with one operation between them: soma, sub, mult, div or resto. Print the integer result and a newline. Print erro for unknown operations, division by zero, or wrong argument count. Valid inputs and results fit in int.",
     [(("8", "div", "3"), "2\n"), (("-5", "resto", "3"), "-2\n"), (("2", "mult", "4"), "8\n"),
      (("5", "soma", "8"), "13\n"), (("5", "div", "0"), "erro\n"), ((), "erro\n")],
     permitidas=("write",))

prog("tab_mult", "C06", "tabuada_par",
     "Receba um inteiro e escreva apenas as multiplicações por 2, 4, 6 e 8, uma por linha, no formato 2 x n = resultado. Os produtos cabem em int. Com outra quantidade de argumentos, escreva só uma quebra.",
     "Read one integer and print only products by 2, 4, 6 and 8, one per line as 2 x n = result. Products fit in int. With another argument count, write only a newline.",
     [(("3",), "2 x 3 = 6\n4 x 3 = 12\n6 x 3 = 18\n8 x 3 = 24\n"),
      (("-1",), "2 x -1 = -2\n4 x -1 = -4\n6 x -1 = -6\n8 x -1 = -8\n"), ((), "\n")],
     permitidas=("write",))

vetor = """
int v[32];
for (int i = 1; i < argc; ++i) {
    v[i - 1] = atoi(argv[i]);
}
"""

for origem, nome, pt, en, casos in (
    ("ft_rev_int_tab", "inverter_final_do_vetor",
     "Inverta a ordem da segunda metade do vetor, a partir de n/2. Altere o próprio vetor.",
     "Reverse the second half of the array in place, starting at n/2.",
     [(("1", "2", "3", "4", "5"), "1,2,5,4,3"), (("4", "7"), "4,7"), ((), "")]),
    ("ft_sort_int_tab", "ordenar_vetor_decrescente",
     "Ordene os n elementos do vetor do maior ao menor, alterando o próprio vetor.",
     "Sort the n elements of the array in place, from largest to smallest.",
     [(("3", "-2", "5", "3"), "5,3,3,-2"), (("1", "0"), "1,0"), ((), "")]),
):
    func(origem, "C01", nome, pt, en, "void {nome}(int *v, unsigned n)", vetor + '''
    @(v, (unsigned)(argc - 1));
    for (int i = 0; i < argc - 1; ++i)
        printf("%s%d", i ? "," : "", v[i]);''', casos)

func("max", "C01", "max",
     "Retorne o maior valor do vetor. Para vetor vazio, retorne 0.",
     "Return the largest value in the array, or zero for an empty array.",
     "int {nome}(const int *v, unsigned n)", vetor + 'printf("%d", @(v, (unsigned)(argc - 1)));',
     [(("3", "5", "-2", "5"), "5"), (("-3", "-6"), "-3"), ((), "0")])

func("swap_bits", "C08", "swap_bits",
     "Troque os quatro bits mais significativos com os quatro menos significativos. O byte 0x3a vira 0xa3.",
     "Swap the four most significant bits with the four least significant bits. The byte 0x3a becomes 0xa3.",
     "unsigned char {nome}(unsigned char byte)",
     'printf("%02x", (unsigned)@((unsigned char)strtoul(argv[1], 0, 16)));',
     [(("3a",), "a3"), (("ff",), "ff"), (("00",), "00"), (("a0",), "0a")])

func("print_bits", "C08", "print_bits",
     "Escreva os oito bits de byte com o mais significativo primeiro, sem separadores nem quebra de linha.",
     "Print the eight bits of byte with the most significant bit first. Omit separators and a newline.",
     "void {nome}(unsigned char byte)", '@((unsigned char)atoi(argv[1]));',
     [(("1",), "00000001"), (("18",), "00010010"), (("255",), "11111111")],
     permitidas=("write",))

prog("print_hex", "C04", "print_hex",
     "Receba um unsigned decimal e mostre seu equivalente hexadecimal em maiúsculas depois de 0x, com quebra de linha. Aceite o zero. Sem um argumento, escreva só a quebra.",
     "Read a decimal unsigned integer and print its uppercase hexadecimal representation after 0x, followed by a newline. Accept zero. Without one argument, print only a newline.",
     [(("255",), "0xFF\n"), (("0",), "0x0\n"), (("4294967295",), "0xFFFFFFFF\n"), ((), "\n")])

func("ft_putstr_non_printable", "C02", "mostrar_bytes_escapados",
     "Escreva bytes ASCII imprimíveis como estão. Para outros bytes, mostre % seguido de duas casas hexadecimais maiúsculas. Não escreva quebra de linha extra.",
     "Print printable ASCII bytes unchanged. Display other bytes as % followed by two uppercase hexadecimal digits. Do not add a newline.",
     "void {nome}(const char *texto)", "@(argv[1]);",
     [(("a\tb\n",), "a%09b%0A"), ((" !~",), " !~"), (("\x7f",), "%7F"), (("",), "")],
     permitidas=("write",))


mostrar_alocado = """
printf("%s", out ? out : "NULL");
free(out);
"""

func("ft_atoi_base", "C04", "ler_base_sem_distinguir_caixa",
     "Leia um número em base de 2 a 16, aceitando letras maiúsculas e minúsculas. Aceite um sinal inicial opcional e pare no primeiro dígito inválido. Sem dígitos ou com base inválida, retorne 0. O valor lido cabe em int.",
     "Read a number in base 2 to 16, accepting uppercase and lowercase letters. Accept an optional leading sign and stop at the first invalid digit. Return 0 with no digits or an invalid base. The value fits in int.",
     "int {nome}(const char *texto, unsigned base)", 'printf("%d", @(argv[1], (unsigned)atoi(argv[2])));',
     [(("Ff?", "16"), "255"), (("-111", "2"), "-7"), (("+52", "8"), "42"), (("9", "8"), "0"), (("A", "17"), "0")])

func("ft_itoa", "C04", "ft_itoa",
     "Converta o inteiro nbr para uma string alocada terminada em '\\0'. Trate negativos, zero e todo o intervalo de int (incluindo INT_MIN e INT_MAX). Retorne NULL se a alocação falhar.",
     "Convert the integer nbr to a newly allocated null-terminated string. Handle negative numbers, zero, and the whole int range (including INT_MIN and INT_MAX). Return NULL on allocation failure.",
     "char *{nome}(int nbr)", 'char *out = @(atoi(argv[1]));' + mostrar_alocado,
     [(("0",), "0"), (("173",), "173"), (("-2147483648",), "-2147483648"), (("2147483647",), "2147483647")],
     permitidas=("malloc",))

func("ft_itoa_base", "C04", "inteiro_em_base_maiuscula",
     "Aloque a representação de n em uma base de 2 a 16 com A a F em maiúsculas e sinal apenas para negativos. Para base inválida ou falha de alocação, retorne NULL.",
     "Allocate the base 2 to 16 representation of n with uppercase A to F and a sign for negative values only. Return NULL for an invalid base or allocation failure.",
     "char *{nome}(int n, unsigned base)", 'char *out = @(atoi(argv[1]), (unsigned)atoi(argv[2]));' + mostrar_alocado,
     [(("255", "16"), "FF"), (("-6", "2"), "-110"), (("0", "8"), "0"), (("34", "17"), "NULL")],
     permitidas=("malloc",))

func("ft_convert_base", "C04", "converter_bases_numeradas",
     "Converta o texto de origem para uma nova string, usando bases inteiras de 2 a 16. Aceite um sinal inicial e letras em qualquer caixa. Leia até um byte que não é dígito da origem. Escreva A a F em maiúsculas e use sinal somente para negativos. Sem dígitos, use 0. Retorne NULL se uma base for inválida ou se malloc falhar. O valor cabe em int.",
     "Convert the input text to a newly allocated string using integer bases from 2 to 16. Accept a leading sign and letters of either case. Stop at the first invalid digit. Use uppercase A to F and a sign only for negative values. Use 0 with no digits. Return NULL for invalid bases or allocation failure. The parsed value fits in int.",
     "char *{nome}(const char *texto, unsigned origem, unsigned destino)",
     'char *out = @(argv[1], (unsigned)atoi(argv[2]), (unsigned)atoi(argv[3]));' + mostrar_alocado,
     [(("2a", "16", "2"), "101010"), (("-111", "2", "16"), "-7"), (("+010", "2", "10"), "2"),
      (("9", "8", "16"), "0"), (("10", "1", "10"), "NULL")],
     permitidas=("malloc",))

func("ft_putnbr_base", "C04", "mostrar_numero_com_alfabeto",
     "Escreva o inteiro em uma base definida por 2 a 32 símbolos diferentes. Proíba espaço, + e - no alfabeto. Se for inválido, escreva ?. Use - antes de um valor negativo e omita a quebra de linha.",
     "Print the integer in a base defined by 2 to 32 unique symbols. Reject spaces, + and - in the alphabet. Print ? for an invalid alphabet. Prefix negative values with - and omit a newline.",
     "void {nome}(int n, const char *alfabeto)", '@(atoi(argv[1]), argv[2]);',
     [(("6", "xy"), "yyx"), (("-5", "abc"), "-bc"), (("0", "abc"), "a"), (("3", "aba"), "?"), (("4", "+x"), "?")],
     permitidas=("write",))

func("ft_rrange", "C07", "faixa_reversa_de_dois_em_dois",
     "Aloque um vetor que começa em alto e decresce de dois em dois até o valor ficar abaixo de baixo. Grave a quantidade em tamanho. Com intervalo vazio ou falha, grave zero e retorne NULL. Os extremos estão entre -1000 e 1000.",
     "Allocate an array starting at alto and decreasing by two until a value would be below baixo. Store the element count in tamanho. For an empty range or failure, store zero and return NULL. Bounds are between -1000 and 1000.",
     "int *{nome}(int baixo, int alto, unsigned *tamanho)",
     '''
     unsigned n = 99;
     int *r = @(atoi(argv[1]), atoi(argv[2]), &n);
     printf("%u", n);
     for (unsigned i = 0; r && i < n; ++i)
         printf(",%d", r[i]);
     free(r);''',
     [(("1", "6"), "3,6,4,2"), (("-2", "2"), "3,2,0,-2"), (("4", "4"), "1,4"), (("4", "2"), "0")],
     permitidas=("malloc",))

func("ft_ultimate_range", "C07", "faixa_fechada_por_endereco",
     "Aloque os inteiros de a a b incluindo as duas pontas e guarde o ponteiro em resultado. Retorne a quantidade. Para intervalo invertido, grave NULL e retorne 0. Em falha de alocação, grave NULL e retorne -1. Os extremos estão entre -1000 e 1000.",
     "Allocate the integers from a through b inclusive and store the pointer in resultado. Return the count. For an inverted range store NULL and return 0. On allocation failure store NULL and return -1. Bounds are between -1000 and 1000.",
     "int {nome}(int **resultado, int a, int b)",
     '''
     int *v = NULL;
     int n = @(&v, atoi(argv[1]), atoi(argv[2]));
     printf("%d", n);
     for (int i = 0; v && i < n; ++i)
         printf(",%d", v[i]);
     free(v);''',
     [(("-1", "2"), "4,-1,0,1,2"), (("5", "5"), "1,5"), (("7", "2"), "0")],
     permitidas=("malloc",))

func("ft_range", "C07", "ft_range",
     "Aloque um vetor de inteiros preenchido com valores consecutivos que começam em start e terminam em end (incluindo start e end) e retorne um ponteiro para o primeiro elemento. Se a alocação falhar, retorne NULL.",
     "Allocate an array of integers, fill it with consecutive values beginning at start and ending at end (inclusive), and return a pointer to the first value. Return NULL on allocation failure.",
     "int *{nome}(int start, int end)",
     '''
     int *v = @(atoi(argv[1]), atoi(argv[2]));
     if (!v)
         return 1;
     long diff = (long)atoi(argv[2]) - (long)atoi(argv[1]);
     long n = (diff < 0 ? -diff : diff) + 1;
     for (long i = 0; i < n; ++i) {
         if (i)
             printf(",");
         printf("%d", v[i]);
     }
     free(v);''',
     [(("1", "3"), "1,2,3"), (("-1", "2"), "-1,0,1,2"), (("0", "0"), "0"), (("0", "-3"), "0,-1,-2,-3")],
     permitidas=("malloc",))

func("ft_split", "C07", "ft_split",
     "Divida a string em palavras delimitadas por espaço, tabulação ou quebra de linha e retorne um vetor de strings terminado em NULL. Se a alocação falhar, libere os blocos já alocados e retorne NULL.",
     "Split a string into words delimited by spaces, tabs, or newlines and return a NULL-terminated array of strings. If allocation fails, release earlier allocations and return NULL.",
     "char **{nome}(char *str)",
     '''
     char **vec = @(argv[1]);
     if (!vec)
         return 1;
     for (unsigned i = 0; vec[i]; ++i) {
         printf("[%s]", vec[i]);
         free(vec[i]);
     }
     free(vec);''',
     [(("  sol\tlua\nrio  ",), "[sol][lua][rio]"), (("",), ""), ((" \t\n ",), ""), (("x",), "[x]")],
     permitidas=("malloc", "free"))

func("ft_strjoin", "C07", "envolver_textos_em_colchetes",
     "Aloque a junção de n textos separados pelo caractere separador e envolva tudo em colchetes. Preserve elementos vazios. Com n zero, retorne uma string alocada com []. Se a alocação falhar, retorne NULL.",
     "Allocate the join of n strings separated by separador, wrapping it in square brackets. Preserve empty items. With n zero, return an allocated []. Return NULL on allocation failure.",
     "char *{nome}(unsigned n, const char *const *textos, char separador)",
     'char *out = @((unsigned)(argc - 2), (const char *const *)argv + 2, argv[1][0]);' + mostrar_alocado,
     [((":", "sol", "lua"), "[sol:lua]"), ((".", "a", "", "c"), "[a..c]"), (("|",), "[]")],
     permitidas=("malloc",))

func("moment", "C07", "idade_em_unidade_curta",
     "Aloque uma descrição da duração em segundos. Use o maior entre dia, hora, minuto e segundo que couber. Descarte a fração e escreva no formato 2 d antes, 1 h antes, 5 min antes ou 20 s antes. Para zero, use 0 s antes. Retorne NULL se a alocação falhar.",
     "Allocate a description of a duration in seconds. Use the largest fitting unit among days, hours, minutes and seconds. Discard fractions and use the form 2 d antes, 1 h antes, 5 min antes or 20 s antes. Use 0 s antes for zero. Return NULL on allocation failure.",
     "char *{nome}(unsigned segundos)", 'char *out = @((unsigned)strtoul(argv[1], 0, 10));' + mostrar_alocado,
     [(("0",), "0 s antes"), (("59",), "59 s antes"), (("65",), "1 min antes"), (("3670",), "1 h antes"), (("219000",), "2 d antes")],
     permitidas=("malloc",))


LISTA = ("nos.h", """
#ifndef NOS_H
#define NOS_H
struct no {
    int valor;
    struct no *seguinte;
};
#endif
""".lstrip())
anexo_lista = {"anexo": LISTA}
montar_lista = """
struct no nos[40];
for (int i = 1; i < argc; ++i) {
    nos[i - 1].valor = atoi(argv[i]);
    nos[i - 1].seguinte = i + 1 < argc ? &nos[i] : NULL;
}
struct no *head = argc > 1 ? nos : NULL;
"""
mostrar_lista = """
for (struct no *p = head; p; p = p->seguinte) {
    printf("%s%d", p == head ? "" : ",", p->valor);
}
"""

func("ft_list_size", "C12", "contar_nos_ate_o_primeiro_zero",
     "Conte os nós desde o início até o primeiro valor zero, sem contá-lo. Se não houver zero, conte a lista inteira. A lista é acíclica.",
     "Count nodes from the start up to but excluding the first zero. If no zero exists, count the entire list. The list is acyclic.",
     "unsigned {nome}(const struct no *inicio)", montar_lista + 'printf("%u", @(head));',
     [(("3", "-2", "0", "7"), "2"), (("0", "3"), "0"), (("4", "3"), "2"), ((), "0")],
     **anexo_lista)

func("ft_list_foreach", "C12", "aplicar_funcao_a_nos_alternados",
     "Chame a função alterar com o endereço de valor dos nós de índices 0, 2, 4 e assim por diante. A lista é acíclica.",
     "Call alterar with the address of the value in nodes at indices 0, 2, 4 and so on. The list is acyclic.",
     "void {nome}(struct no *inicio, void (*alterar)(int *))",
     montar_lista + '@(head, duplicar);' + mostrar_lista,
     [(("1", "2", "3", "4", "5"), "2,2,6,4,10"), (("9",), "18"), ((), "")],
     preludio="static void duplicar(int *n) { *n *= 2; }",
     **anexo_lista)

func("ft_list_push_front", "C12", "inserir_par_no_inicio",
     "Insira no início um nó com o valor recebido se ele for par, inclusive zero. Para ímpar ou falha de alocação, preserve a lista. O endereço do início é válido.",
     "Prepend a node with the supplied value if it is even, including zero. Preserve the list for odd values or allocation failure. The address of the head pointer is valid.",
     "void {nome}(struct no **inicio, int valor)",
     '''
     struct no initial = {7, NULL};
     struct no *head = &initial;
     if (argc == 3 && atoi(argv[2]))
         head = NULL;
     struct no *before = head;
     @(&head, atoi(argv[1]));
     ''' + mostrar_lista + '''
     if (head != before)
         free(head);''',
     [(("4",), "4,7"), (("9",), "7"), (("0", "1"), "0"), (("3", "1"), "")],
     anexo=LISTA,
     permitidas=("malloc",))

func("ft_list_remove_if", "C12", "remover_nos_do_intervalo",
     "Remova e libere todos os nós cujos valores estejam no intervalo fechado de a a b. Preserve a ordem dos demais. O ponteiro para início é válido e os nós foram alocados individualmente.",
     "Unlink and free every node whose value is within the inclusive interval a to b. Preserve the order of other nodes. The head pointer address is valid and nodes are individually allocated.",
     "void {nome}(struct no **inicio, int a, int b)",
     '''
     struct no *head = NULL;
     for (int i = argc - 1; i >= 3; --i) {
         struct no *p = malloc(sizeof *p);
         if (!p)
             return 1;
         *p = (struct no){atoi(argv[i]), head};
         head = p;
     }
     @(&head, atoi(argv[1]), atoi(argv[2]));
     ''' + mostrar_lista + '''
     while (head) {
         struct no *p = head;
         head = head->seguinte;
         free(p);
     }''',
     [(("2", "4", "2", "5", "4", "4", "8"), "5,8"), (("0", "1", "0", "1"), ""),
      (("4", "2", "3", "2"), "3,2"), (("0", "4"), "")],
     anexo=LISTA,
     permitidas=("free",))

func("cycle_detector", "C12", "cycle_detector",
     "Retorne quantos nós pertencem ao ciclo da lista. Retorne zero se a lista terminar em NULL. Não altere os nós.",
     "Return the number of nodes belonging to the list's cycle. Return zero for a list ending in NULL. Do not modify nodes.",
     "unsigned {nome}(const struct no *inicio)",
     '''
     struct no v[32];
     int n = atoi(argv[1]), inicio = atoi(argv[2]);
     for (int i = 0; i < n; ++i)
         v[i] = (struct no){i, i + 1 < n ? &v[i + 1] : inicio < 0 ? NULL : &v[inicio]};
     printf("%u", @(n ? v : NULL));''',
     [(("5", "2"), "3"), (("4", "0"), "4"), (("1", "0"), "1"), (("5", "-1"), "0"), (("0", "-1"), "0")],
     **anexo_lista)

func("sort_list", "C12", "sort_list",
     "Use a função comparar para ordenar de forma estável uma lista acíclica. Um resultado negativo indica que a deve vir antes de b. Religue os nós existentes e retorne o novo início. Preserve o valor de cada nó.",
     "Use comparar to stable-sort an acyclic list. A negative result means a precedes b. Relink the existing nodes and return the new head. Preserve every node's value.",
     "struct no *{nome}(struct no *inicio, int (*comparar)(int, int))",
     montar_lista + 'head = @(head, decrescente);' + mostrar_lista +
     '''
     for (int i = 1; i < argc; ++i)
         if (nos[i - 1].valor != atoi(argv[i]))
             return 1;''',
     [(("3", "6", "1", "6", "-1"), "6,6,3,1,-1"), (("12",), "12"), ((), "")],
     preludio="static int decrescente(int a, int b) { return (b > a) - (b < a); }",
     **anexo_lista)


func("flood_fill", "C08", "flood_fill",
     "Troque por X apenas a região ligada horizontal ou verticalmente ao byte na posição (x, y), começando por zero. Células pertencem à região se tiverem o mesmo byte inicial. A matriz tem até 16 linhas de até 16 bytes. Um ponto fora da matriz deixa tudo igual.",
     "Replace only the region connected horizontally or vertically to (x, y) with X, using zero-based coordinates. Cells belong to the region if they have the original byte. The matrix has at most 16 rows of at most 16 bytes. An out-of-bounds point leaves it unchanged.",
     "void {nome}(char **mapa, int largura, int altura, int x, int y)",
     '''
     int altura = argc - 3, largura = (int)strlen(argv[3]);
     @(argv + 3, largura, altura, atoi(argv[1]), atoi(argv[2]));
     for (int i = 3; i < argc; ++i)
         puts(argv[i]);''',
     [(("0", "0", "aab", "abb", "aba"), "XXb\nXbb\nXba\n"),
      (("0", "0", "ab", "ba"), "Xb\nba\n"), (("9", "0", "abc"), "abc\n"),
      (("0", "0", "XX", "XA"), "XX\nXA\n")])

prog("count_island", "C10", "count_island",
     "Leia da entrada padrão um mapa retangular com até 16 linhas de 16 bytes, cada linha terminada por quebra. Ponto é água e + é terra. Conecte terra também pelas diagonais e rotule cada ilha com uma letra a partir de A, em ordem de encontro por linha. Haverá no máximo 26 ilhas. Escreva o mapa rotulado. Entrada vazia produz saída vazia.",
     "Read a rectangular map of up to 16 newline-terminated rows of up to 16 bytes. A dot is water and + is land. Connect diagonals too and label islands with letters starting at A in first-seen row order. There are at most 26 islands. Print the labeled map. Empty input produces no output.",
     [((), "A..B\n.A..\n..A.\n", "+..+\n.+..\n..+.\n"),
      ((), "AAA\n...\n", "+++\n...\n"), ((), "A.B\n...\nC.D\n", "+.+\n...\n+.+\n"), ((), "", "")],
     permitidas=("read", "write"))

func("ft_ten_queens_puzzle", "C05", "seis_rainhas",
     "Com recursão, coloque seis rainhas em um tabuleiro 6 por 6 sem que duas compartilhem linha, coluna ou diagonal. Escreva cada solução em ordem lexicográfica como seis dígitos de 0 a 5, um por coluna, seguidos de uma quebra. Retorne a quantidade de soluções.",
     "Recursively place six queens on a 6 by 6 board with no shared row, column or diagonal. Print all solutions in lexical order as six digits from 0 to 5, one row per column, followed by a newline. Return the number of solutions.",
     "int {nome}(void)", 'printf("total=%d", @());',
     [((), "135024\n251403\n304152\n420531\ntotal=4")],
     permitidas=("write",))

prog("brainfuck", "C08", "brainfuck",
     "Interprete um argumento como programa de fita de 128 bytes inicialmente zerados. O cursor começa no byte 0 e circula nas bordas. > e < movem o cursor, + e - alteram o byte com volta módulo 256, ponto escreve o byte, ! zera o byte e [ ] repetem enquanto o byte atual for diferente de zero. Ignore outros caracteres. Os colchetes sempre estão balanceados. Com outra quantidade de argumentos, escreva apenas uma quebra de linha.",
     "Interpret one argument as a program on a zero-filled tape of 128 bytes. The cursor starts at byte 0 and wraps at both ends. > and < move the cursor, + and - change the byte modulo 256, period prints the byte, ! sets it to zero, and [ ] loop while the current byte is nonzero. Ignore other characters. Brackets are always balanced. With another argument count, write only a newline.",
     [(("++++++++[>++++++++<-]>+.",), "A"), (("<++++++++[>++++++++<-]>++.",), "B"),
      (("+[!][+[+]]abc",), ""), ((), "\n")])

prog("infin_add", "C04", "somar_tres_numeros_longos",
     "Some exatamente três inteiros decimais não negativos de até 2000 dígitos cada, sem convertê-los para tipos inteiros nativos. Mostre a soma sem zeros iniciais e termine com quebra de linha. Mostre 0 quando a soma for zero. Com outra quantidade de argumentos, escreva só a quebra.",
     "Add exactly three nonnegative decimal integers of up to 2000 digits each, without converting the whole values to native integers. Print the sum without leading zeroes and end with a newline. Print 0 for zero. With another argument count, write only the newline.",
     [(("999999999999999999999999", "1", "2"), "1000000000000000000000002\n"),
      (("000", "0", "0000"), "0\n"), (("21", "009", "30"), "60\n"), (("9", "7"), "\n")],
     permitidas=("write",))

prog("infin_mult", "C04", "multiplicar_com_digitos_agrupados",
     "Multiplique dois inteiros decimais com sinal negativo opcional e até 2000 dígitos por argumento. Não converta o número inteiro para um tipo nativo. Escreva o produto em decimal, sem zeros à esquerda, com _ a cada três dígitos contados da direita. Termine com quebra de linha. O produto zero não leva sinal. Com outra quantidade de argumentos, escreva só a quebra.",
     "Multiply two decimal integers with an optional minus sign and at most 2000 digits each. Do not convert entire values to native integers. Print the decimal product without leading zeroes, grouping digits in threes from the right using _. End with a newline. Zero has no sign. With another argument count, write only a newline.",
     [(("0012", "-0100"), "-1_200\n"), (("99", "101"), "9_999\n"), (("-00", "23"), "0\n"),
      (("12345678901234567890", "123456789"), "1_524_157_875_171_467_887_501_905_210\n"), ((), "\n")],
     permitidas=("write",))

func("print_memory", "C08", "print_memory",
     "Mostre n bytes, até oito por linha. Em cada linha, os bytes viram pares hexadecimais maiúsculos separados por espaços. Acrescente um espaço, uma barra vertical e o texto ASCII. No texto, represente bytes não imprimíveis por ?. Termine cada linha com quebra. Não preencha a última linha com espaços extras.",
     "Print n bytes in rows of up to eight. Each row starts with uppercase hexadecimal byte pairs separated by spaces. Add a space, a vertical bar and the ASCII text, using ? for nonprintable bytes. End each row with a newline. Do not add padding to the last row.",
     "void {nome}(const unsigned char *bytes, unsigned n)",
     '''
     unsigned char data[64];
     unsigned n = (unsigned)strlen(argv[1]) / 2;
     for (unsigned i = 0; i < n; ++i) {
         char par[] = {argv[1][i * 2], argv[1][i * 2 + 1], 0};
         data[i] = (unsigned char)strtoul(par, 0, 16);
     }
     @(data, n);''',
     [(("4142000a",), "41 42 00 0A |AB??\n"),
      (("303132333435363741",), "30 31 32 33 34 35 36 37 |01234567\n41 |A\n"), (("",), "")],
     permitidas=("write",))

prog("rpn_calc", "C06", "rpn_calc",
     "Receba uma expressão pós-fixa em um argumento. Os termos são separados por vírgula e são inteiros decimais ou os operadores +, -, *, / e %. Aplique o operador aos dois últimos números, na ordem de chegada. Mostre o único resultado final com quebra de linha. Mostre erro se a expressão for inválida, houver divisão por zero ou sobrar mais de um número. Até 64 termos, sem espaços. Os números e resultados válidos cabem em int.",
     "Read one comma-separated postfix expression of decimal integers and +, -, *, / or %. Apply each operator to the last two numbers in their original order. Print the single result and a newline. Print erro for invalid expressions, division by zero or leftover numbers. Up to 64 tokens with no spaces. Valid numbers and results fit in int.",
     [(("8,3,-,2,*",), "10\n"), (("-9,2,/",), "-4\n"), (("7,3,%",), "1\n"),
      (("2,0,/",), "erro\n"), (("2,+",), "erro\n"), (("2,3",), "erro\n"), (("2,",), "erro\n"), ((), "erro\n")],
     permitidas=("write",))

prog("str_maxlenoc", "C06", "trecho_comum_sem_distinguir_caixa",
     "Mostre o trecho contíguo mais longo presente em todos os argumentos, ignorando caixa nas letras ASCII. Preserve a escrita do primeiro texto e escolha a ocorrência inicial mais cedo em empate. Termine com quebra de linha. Sem argumentos ou sem trecho comum, escreva só a quebra. Cada texto tem no máximo 60 bytes.",
     "Print the longest contiguous substring shared by all arguments, ignoring ASCII letter case. Preserve the first argument's spelling and choose its earliest position on ties. End with a newline. With no argument or no common substring, write only the newline. Each string is at most 60 bytes.",
     [(("LuaSOL", "xluas", "LUASOL"), "LuaS\n"), (("ab", "BA", "baba"), "a\n"),
      (("C", "d"), "\n"), (("Sol",), "Sol\n"), ((), "\n")],
     permitidas=("write",))


prog("aff_z", "C06", "aff_z",
     "Com um texto como argumento, escreva a primeira letra 'z' minúscula encontrada seguida de quebra de linha. Se não houver 'z', escreva apenas a quebra. Se o número de argumentos não for 1, escreva 'z' seguido de quebra de linha.",
     "Take a string and display the first 'z' character it contains, followed by a newline. If the string contains no 'z', display only a newline. If the number of parameters is not 1, display 'z' followed by a newline.",
     [(("zaz sent le poney",), "z\n"), (("dubO a POIL",), "\n"), (("",), "\n"), ((), "z\n"), (("a", "b"), "z\n")])

prog("search_and_replace", "C06", "search_and_replace",
     "Receba um texto, um byte a procurar e um byte de substituição. Escreva o texto trocando todas as ocorrências encontradas e termine com uma quebra de linha. Se faltarem argumentos ou se a busca ou substituição não tiver exatamente um byte, escreva somente a quebra.",
     "Read a string, a byte to find and a replacement byte. Print the string with all occurrences replaced and end with a newline. With the wrong number of arguments or a find or replacement string other than one byte, print only the newline.",
     [(("banana", "a", "o"), "bonono\n"), (("a b", " ", "-"), "a-b\n"),
      (("abc", "x", "y"), "abc\n"), (("abc", "ab", "x"), "\n"), ((), "\n")])


# --- Exercícios complementares dos PDFs (C00 e C08) ---

func(None, "C00", "ft_putchar",
     "Escreva uma função que exiba o caractere passado como parâmetro usando write(1, &c, 1).",
     "Write a function that displays the character passed as a parameter using write(1, &c, 1).",
     "void {nome}(char c)", "@(argv[1][0]);",
     [(("a",), "a"), (("Z",), "Z"), (("0",), "0")],
     permitidas=("write",))

func(None, "C00", "ft_is_negative",
     "Crie uma função que exiba 'N' se n for negativo, ou 'P' se n for positivo ou zero.",
     "Create a function that displays 'N' if n is negative, or 'P' if n is positive or null.",
     "void {nome}(int n)", "@(atoi(argv[1]));",
     [(("-1",), "N"), (("0",), "P"), (("42",), "P"), (("-2147483648",), "N")],
     permitidas=("write",))

func(None, "C00", "ft_print_comb",
     "Crie uma função que exiba todas as combinações únicas de três dígitos distintos em ordem crescente, separadas por \", \".",
     "Create a function that displays all unique combinations of three distinct digits in ascending order, separated by \", \".",
     "void {nome}(void)", "@();",
     [((), ", ".join(f"{a}{b}{c}" for a in range(10) for b in range(a + 1, 10) for c in range(b + 1, 10)))],
     permitidas=("write",))

func(None, "C00", "ft_print_comb2",
     "Crie uma função que exiba todas as combinações diferentes de dois números de dois dígitos distintos (XX XX) entre 00 e 99 em ordem crescente, separadas por \", \".",
     "Create a function that displays all different combinations of two two-digit numbers (XX XX) between 00 and 99 in ascending order, separated by \", \".",
     "void {nome}(void)", "@();",
     [((), ", ".join(f"{a:02d} {b:02d}" for a in range(100) for b in range(a + 1, 100)))],
     permitidas=("write",))

func(None, "C00", "ft_print_combn",
     "Crie uma função que exiba todas as combinações únicas de n dígitos distintos (0 < n < 10) em ordem crescente, separadas por \", \".",
     "Create a function that displays all unique combinations of n distinct digits (0 < n < 10) in ascending order, separated by \", \".",
     "void {nome}(int n)", "@(atoi(argv[1]));",
     [
         (("1",), "0, 1, 2, 3, 4, 5, 6, 7, 8, 9"),
         (("2",), ", ".join(f"{a}{b}" for a in range(10) for b in range(a + 1, 10))),
         (("9",), "012345678, 012345679, 012345689, 012345789, 012346789, 012356789, 012456789, 013456789, 023456789, 123456789"),
     ],
     permitidas=("write",))

cabecalho_ex("C08", "ft.h",
             "Crie o arquivo ft.h contendo os protótipos de ft_putchar, ft_swap, ft_putstr, ft_strlen e ft_strcmp.",
             "Create ft.h containing the prototypes of ft_putchar, ft_swap, ft_putstr, ft_strlen, and ft_strcmp.",
             [((), "ok\n")],
             '''
             #include <stdio.h>
             #include "ft.h"
             void ft_putchar(char c) { (void)c; }
             void ft_swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }
             void ft_putstr(char *str) { (void)str; }
             int ft_strlen(char *str) { int n = 0; while (str[n]) ++n; return n; }
             int ft_strcmp(char *s1, char *s2) { return *s1 - *s2; }
             int main(void) {
                 int a = 1, b = 2;
                 ft_putchar('x');
                 ft_swap(&a, &b);
                 ft_putstr("ok");
                 if (ft_strlen("ab") == 2 && ft_strcmp("a", "a") == 0 && a == 2)
                     printf("ok\\n");
                 return 0;
             }''')

cabecalho_ex("C08", "ft_boolean.h",
             "Crie ft_boolean.h para compilar o programa de teste com t_bool, TRUE, FALSE, EVEN(nbr), EVEN_MSG, ODD_MSG e SUCCESS.",
             "Create ft_boolean.h so the test program compiles with t_bool, TRUE, FALSE, EVEN(nbr), EVEN_MSG, ODD_MSG, and SUCCESS.",
             [((), "I have an even number of arguments.\n"), (("a",), "I have an odd number of arguments.\n")],
             '''
             #include "ft_boolean.h"
             void ft_putstr(char *str) { while (*str) write(1, str++, 1); }
             t_bool ft_is_even(int nbr) { return ((EVEN(nbr)) ? TRUE : FALSE); }
             int main(int argc, char **argv) {
                 (void)argv;
                 if (ft_is_even(argc - 1) == TRUE)
                     ft_putstr(EVEN_MSG);
                 else
                     ft_putstr(ODD_MSG);
                 return (SUCCESS);
             }''')

cabecalho_ex("C08", "ft_abs.h",
             "Crie ft_abs.h definindo a macro ABS(Value) que substitui o argumento pelo seu valor absoluto.",
             "Create ft_abs.h defining the macro ABS(Value) that replaces its argument with its absolute value.",
             [(("-5",), "5\n"), (("0",), "0\n"), (("7",), "7\n")],
             '''
             #include <stdio.h>
             #include <stdlib.h>
             #include "ft_abs.h"
             int main(int argc, char **argv) {
                 (void)argc;
                 int x = atoi(argv[1]);
                 printf("%d\\n", ABS(x));
                 return 0;
             }''')

cabecalho_ex("C08", "ft_point.h",
             "Crie ft_point.h definindo o tipo t_point com campos inteiros x e y para compilar o programa de teste.",
             "Create ft_point.h defining t_point with integer fields x and y so the test program compiles.",
             [((), "42 21\n")],
             '''
             #include <stdio.h>
             #include "ft_point.h"
             void set_point(t_point *point) { point->x = 42; point->y = 21; }
             int main(void) {
                 t_point point;
                 set_point(&point);
                 printf("%d %d\\n", point.x, point.y);
                 return (0);
             }''')

STOCK_STR = ("ft_stock_str.h", """#ifndef FT_STOCK_STR_H
# define FT_STOCK_STR_H
typedef struct s_stock_str
{
    int size;
    char *str;
    char *copy;
} t_stock_str;
#endif
""")

func(None, "C08", "ft_strs_to_tab",
     "Crie uma função que transforme um vetor de strings av de tamanho ac em um vetor alocado de t_stock_str terminado com str = 0. Retorne NULL em caso de erro.",
     "Create a function that transforms an array of strings av of size ac into an allocated array of t_stock_str terminated with str = 0. Return NULL on error.",
     "struct s_stock_str *{nome}(int ac, char **av)",
     '''
     t_stock_str *tab = @(argc - 1, argv + 1);
     if (!tab)
         return 1;
     for (int i = 0; tab[i].str; ++i) {
         printf("[%d:%s:%s]", tab[i].size, tab[i].str, tab[i].copy);
         free(tab[i].copy);
     }
     free(tab);''',
     [(("sol", "lua"), "[3:sol:sol][3:lua:lua]"), ((), "")],
     permitidas=("malloc", "free"),
     anexo=STOCK_STR)

func(None, "C08", "ft_show_tab",
     "Crie uma função que exiba cada elemento de um vetor de t_stock_str (par): str, size e copy, cada um seguido de '\\n', usando write.",
     "Create a function that displays each element of a t_stock_str array (par): str, size, and copy, each followed by '\\n', using write.",
     "void {nome}(struct s_stock_str *par)",
     '''
     t_stock_str tab[3] = {
         {3, "sol", "SOL"},
         {2, "42", "42"},
         {0, 0, 0},
     };
     @(tab);''',
     [((), "sol\n3\nSOL\n42\n2\n42\n")],
     permitidas=("write",),
     anexo=STOCK_STR)
