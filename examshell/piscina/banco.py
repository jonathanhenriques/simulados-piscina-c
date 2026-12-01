"""Enunciados e casos de teste escritos para o simulado."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Caso:
    entrada: tuple[str, ...]
    saida: bytes


@dataclass(frozen=True)
class Exercicio:
    nome: str
    pt: str
    en: str
    permitidas: tuple[str, ...]
    casos: tuple[Caso, ...]
    prototipo: str = ""
    corpo_teste: str = ""
    varios_arquivos: bool = False

    @property
    def arquivo(self):
        return None if self.varios_arquivos else f"{self.nome}.c"


BANCO = {}


FORMATOS_DE_TESTE = {
    "ft_strcpy": (
        "O corretor mostra texto copiado | terminador correto | retornou o endereço de destino. Nas duas últimas partes, 1 indica sim.",
        "The grader shows copied text | terminator correct | returned the destination address. In the last two fields, 1 means yes.",
    ),
    "ft_strdup": (
        "O corretor mostra texto copiado | terminador correto. O valor 1 indica terminador correto.",
        "The grader shows copied text | terminator correct. The value 1 means the terminator is correct.",
    ),
    "ft_strrev": (
        "O corretor mostra texto no próprio vetor | retornou o mesmo endereço. O valor 1 indica sim.",
        "The grader shows text in the original array | returned the same address. The value 1 means yes.",
    ),
    "ft_strcmp": (
        "O corretor mostra o sinal do retorno como -1, 0 ou 1.",
        "The grader displays the sign of the return value as -1, 0, or 1.",
    ),
    "ft_swap": (
        "O corretor mostra os dois valores depois da troca, separados por espaço.",
        "The grader displays the two values after the swap, separated by a space.",
    ),
}


def programa(nome, pt, en, exemplos, *, permitidas=("write",), varios=False):
    BANCO[nome] = Exercicio(
        nome, pt, en, permitidas,
        tuple(Caso(args, saida.encode("ascii")) for args, saida in exemplos),
        varios_arquivos=varios,
    )


def funcao(nome, pt, en, prototipo, corpo, exemplos, *, permitidas=()):
    BANCO[nome] = Exercicio(
        nome, pt, en, permitidas,
        tuple(Caso(args, saida.encode("ascii")) for args, saida in exemplos),
        prototipo, corpo,
    )


programa("aff_a",
    "Com um argumento, procure a letra a minúscula. Se ela aparecer, escreva um único a. Termine com uma quebra de linha. Com qualquer outra quantidade de argumentos, escreva a seguido de quebra de linha.",
    "With one argument, look for lowercase a. If present, print a single a. Then print a newline. With any other argument count, print a followed by a newline.",
    [(("casa",), "a\n"), (("ABC",), "\n"), (("",), "\n"), ((), "a\n"), (("x", "y"), "a\n")])
programa("aff_z",
    "Escreva a letra z minúscula seguida de uma quebra de linha. A saída é a mesma para qualquer quantidade ou conteúdo dos argumentos.",
    "Print a lowercase z followed by a newline for every argument count and value.",
    [((), "z\n"), (("zero",), "z\n"), (("lua",), "z\n"), (("a", "b"), "z\n")])
programa("hello",
    'Escreva exatamente Hello World! e termine com uma quebra de linha.',
    'Print exactly Hello World! followed by a newline.',
    [((), "Hello World!\n")])
programa("ft_countdown",
    "Escreva os dígitos de 9 até 0, juntos e nessa ordem. Termine com uma quebra de linha.",
    "Print the digits from 9 down to 0 without separators, followed by a newline.",
    [((), "9876543210\n")])
programa("only_a",
    "Produza um único caractere a minúsculo, sem quebra de linha.",
    "Produce a single lowercase a with no newline.",
    [((), "a")])
programa("only_z",
    "Produza um único caractere z minúsculo, sem quebra de linha.",
    "Produce a single lowercase z with no newline.",
    [((), "z")])
programa("maff_alpha",
    "Escreva o alfabeto de a até z. Use minúsculas nas posições ímpares e maiúsculas nas posições pares, contando a como posição 1. Termine com uma quebra de linha.",
    "Print the alphabet from a to z. Use lowercase in odd positions and uppercase in even positions, with a at position 1. End with a newline.",
    [((), "aBcDeFgHiJkLmNoPqRsTuVwXyZ\n")])
programa("maff_revalpha",
    "Escreva o alfabeto de z até a. Na ordem da saída, use minúscula na primeira posição, maiúscula na segunda e repita a alternância. Termine com uma quebra de linha.",
    "Print the alphabet from z to a. Use lowercase for the first letter, uppercase for the second, and keep alternating. End with a newline.",
    [((), "zYxWvUtSrQpOnMlKjIhGfEdCbA\n")])
programa("aff_first_param",
    "Escreva o primeiro argumento, se existir, e termine com uma quebra de linha. Ignore os argumentos seguintes.",
    "Print the first argument if present, then a newline. Ignore further arguments.",
    [(("azul", "verde"), "azul\n"), (("com espaco",), "com espaco\n"), (("", "b"), "\n"), ((), "\n")])
programa("aff_last_param",
    "Escreva o último argumento, se existir, e termine com uma quebra de linha.",
    "Print the last argument if present, then a newline.",
    [(("norte", "sul"), "sul\n"), (("sul",), "sul\n"), (("a", "b", ""), "\n"), ((), "\n")])
programa("paramsum",
    "Mostre em decimal quantos argumentos foram passados ao programa. O nome do programa fica fora da contagem. Termine com uma quebra de linha.",
    "Print the number of arguments in decimal, excluding the program name. End with a newline.",
    [((), "0\n"), (("",), "1\n"), (("um", "dois", "tres"), "3\n"), (("x",) * 12, "12\n")])
programa("first_word",
    "Com um argumento, escreva a primeira palavra. Espaços e tabulações separam palavras. Se a entrada estiver vazia, contiver só separadores ou a quantidade de argumentos for diferente de um, escreva apenas a quebra de linha. Termine toda saída com quebra de linha.",
    "With one argument, print its first word. Spaces and tabs are word separators. With no word or the wrong argument count, print only a newline. End every output with a newline.",
    [(("ola mundo",), "ola\n"), ((" \t sol\tlua",), "sol\n"), (("um",), "um\n"), ((" \t ",), "\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("last_word",
    "Com um argumento, escreva a última palavra. Considere espaço e tabulação como separadores. Termine com quebra de linha. Se não houver palavra ou a quantidade de argumentos for diferente de um, escreva só a quebra de linha.",
    "With one argument, print the last word using space and tab as separators. End with a newline. With no word or the wrong argument count, print only a newline.",
    [(("sol lua",), "lua\n"), ((" \t rio\tmar  \t",), "mar\n"), (("um",), "um\n"), (("  ",), "\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("rev_print",
    "Inverta a sequência de caracteres ASCII do único argumento e escreva o resultado. Termine com uma quebra de linha. Sem exatamente um argumento, escreva somente a quebra.",
    "Reverse the ASCII characters of the sole argument and print the result. End with a newline. With any other argument count, only print the newline.",
    [(("areia!",), "!aiera\n"), (("a b",), "b a\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("ulstr",
    "Troque maiúsculas por minúsculas e vice-versa no único argumento. Preserve os demais caracteres ASCII. Termine com quebra de linha. Sem exatamente um argumento, imprima só a quebra de linha.",
    "Toggle the case of ASCII letters in the sole argument and keep other characters. End with a newline. With any other argument count, print only a newline.",
    [(("Sol 42!",), "sOL 42!\n"), (("aZ\tbY",), "Az\tBy\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("rotone",
    "Avance cada letra ASCII do único argumento uma posição no alfabeto. Depois de z vem a, e depois de Z vem A. Preserve a caixa e os demais caracteres. Termine com quebra de linha. Se a contagem de argumentos estiver incorreta, escreva só a quebra.",
    "Shift each ASCII letter by one position, wrapping z to a and Z to A. Keep case and other characters. End with a newline. With other than one argument, print only a newline.",
    [(("Az-z9",), "Ba-a9\n"), (("abc XYZ",), "bcd YZA\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("rot_13",
    "Avance cada letra ASCII do único argumento 13 posições, voltando ao começo do mesmo alfabeto quando necessário. Preserve a caixa e outros caracteres. Termine com quebra de linha. Com quantidade incorreta de argumentos, escreva apenas a quebra.",
    "Shift each ASCII letter of the single argument by 13 positions, wrapping within the same case. Leave other characters as written. End with a newline, and output only that newline if the argument count is wrong.",
    [(("Abz-7",), "Nom-7\n"), (("nOp",), "aBc\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("alpha_mirror",
    "Espelhe cada letra do único argumento no alfabeto ASCII. Por exemplo, a vira z e B vira Y. Preserve outros caracteres e termine com quebra de linha. Com quantidade incorreta de argumentos, imprima só a quebra.",
    "Mirror each letter in the ASCII alphabet, so a becomes z and B becomes Y. Preserve other characters and end with a newline. With the wrong argument count, print only a newline.",
    [(("Casa 9",), "Xzhz 9\n"), (("aBz",), "zYa\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("repeat_alpha",
    "No único argumento, repita cada letra ASCII conforme sua posição no alfabeto, começando em 1. Preserve a caixa e escreva os outros caracteres uma vez. Com quantidade incorreta de argumentos, escreva apenas a quebra de linha. Termine a saída com quebra de linha.",
    "Repeat each ASCII letter in the single argument according to its one-based alphabetical position. Preserve case and print other characters once. End with a newline, or print only a newline if the argument count is wrong.",
    [(("aB!",), "aBB!\n"), (("c-a",), "ccc-a\n"), (("z",), "z" * 26 + "\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("search_and_replace",
    "Receba o texto, o caractere a procurar e o substituto como três argumentos. Troque todas as ocorrências do caractere solicitado. Se a quantidade de argumentos estiver errada ou se o segundo ou terceiro não contiver exatamente um caractere ASCII, escreva só a quebra de linha. Termine toda saída com quebra de linha.",
    "Take three arguments: text, target character, and replacement. Replace every occurrence. If the argument count is wrong or either character argument does not contain exactly one ASCII character, print only a newline. End every output with a newline.",
    [(("banana", "a", "o"), "bonono\n"), (("lua", "x", "z"), "lua\n"), (("ab", "ab", "c"), "\n"), (("ab", "", "c"), "\n"), (("a!", "!", ""), "\n"), (("", "a", "z"), "\n"), ((), "\n")],
    permitidas=("write", "exit"))
programa("inter",
    "Receba dois argumentos. Percorra o primeiro e escreva os caracteres também presentes no segundo, uma única vez por caractere, na ordem em que aparecem no primeiro. Termine com uma quebra de linha. Com quantidade incorreta de argumentos, escreva só a quebra.",
    "Take two arguments. Traverse the first and print characters also found in the second, once per character and in first-argument order. End with a newline. With a different argument count, print only a newline.",
    [(("banana", "ana"), "an\n"), (("cbaac", "abc"), "cba\n"), (("a-b", "b-a"), "a-b\n"), (("abc", "xyz"), "\n"), (("", "a"), "\n"), ((), "\n")])
programa("union",
    "Receba dois argumentos. Leia todos os caracteres do primeiro e depois os do segundo. Mostre cada caractere apenas na primeira vez em que aparecer. Termine com quebra de linha. Com quantidade incorreta de argumentos, escreva só a quebra.",
    "Read the first argument and then the second, printing each character on its first occurrence. End with a newline. With other than two arguments, only print a newline.",
    [(("banana", "uva"), "banuv\n"), (("b-a", "ab+"), "b-a+\n"), (("", "aba"), "ab\n"), (("", ""), "\n"), ((), "\n")])
programa("wdmatch",
    "Receba duas cadeias. Verifique se todos os caracteres da primeira podem ser encontrados na segunda, na mesma ordem, com ou sem caracteres intermediários. Imprima a primeira cadeia se for possível e termine com quebra de linha. Se não for possível ou a quantidade de argumentos estiver errada, imprima só a quebra.",
    "Take two strings. Determine whether the first occurs as an ordered subsequence of the second, allowing gaps. Print the first string and a newline if it does. On failure or the wrong argument count, print only a newline.",
    [(("sol", "sapo ol"), "sol\n"), (("lua", "aul"), "\n"), (("aa", "aba"), "aa\n"), (("aa", "a"), "\n"), (("", "abc"), "\n"), ((), "\n")])
programa("epur_str",
    "Com um argumento, escreva as palavras separadas por um único espaço. Considere espaço e tabulação como separadores e elimine separadores do começo e do fim. Termine com quebra de linha. Se não houver palavras ou se a contagem de argumentos estiver errada, escreva só a quebra.",
    "With one argument, print its words separated by one space. Treat spaces and tabs as separators and omit separators at the ends. End with a newline. On empty input or the wrong argument count, print only a newline.",
    [((" \t sol  e\t lua ",), "sol e lua\n"), (("  um  ",), "um\n"), ((" \t",), "\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("expand_str",
    "Com um argumento, escreva as palavras separadas por três espaços. Espaço e tabulação delimitam as palavras. Retire separadores do começo e do fim e termine com quebra de linha. Se não houver palavras ou se a contagem de argumentos estiver errada, escreva só a quebra.",
    "With one argument, rewrite it with three spaces between words. Spaces and tabs delimit words. Remove leading and trailing separators and end with a newline. With no words or the wrong argument count, print only a newline.",
    [((" \t sol  e\t lua ",), "sol   e   lua\n"), (("  um  ",), "um\n"), ((" \t",), "\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("rostring",
    "Mova a primeira palavra do primeiro argumento para o fim. Preserve a ordem das outras palavras e separe a saída com um espaço. Use espaço e tabulação para separar palavras. Ignore argumentos adicionais. Termine com quebra de linha, mesmo se não houver nenhuma palavra.",
    "Move the first word of the first argument to the end. Retain the order of the other words and join them with single spaces. Spaces and tabs delimit words. Ignore further arguments. End with a newline, even if there are no words.",
    [(("  sol\tlua  mar ",), "lua mar sol\n"), (("um",), "um\n"), (("a b", "c d"), "b a\n"), ((" \t ",), "\n"), ((), "\n")],
    permitidas=("write", "malloc", "free"))
programa("rstr_capitalizer",
    "Trate cada argumento separadamente. Dentro de cada palavra, use maiúscula na última posição se ela for uma letra e minúscula nas outras letras. Preserve os demais caracteres e separadores (espaço e tabulação). Termine cada argumento com quebra de linha. Sem argumentos, escreva uma quebra de linha.",
    "Process each argument separately. In each word, capitalize its last character if it is a letter and lowercase other letters. Preserve other characters and separators (spaces and tabs). Print a newline after each argument. With no arguments, print one newline.",
    [(("SoL LUA",), "soL luA\n"), (("A!\tb\t", "  MAR"), "a!\tB\t\n  maR\n"), (("",), "\n"), ((), "\n")])
programa("do_op",
    "Receba um inteiro decimal, um operador e outro inteiro. Escreva o resultado de +, -, *, / ou %, seguido de quebra de linha. Use a divisão inteira de C. Os operandos e resultados válidos cabem em int e os divisores são diferentes de zero. Com quantidade incorreta de argumentos, escreva só a quebra.",
    "Take a decimal integer, an operator and another integer. Print the result of +, -, *, / or % followed by a newline. Use C integer division. Valid operands and results fit an int, and divisors are nonzero. With the wrong argument count, print only a newline.",
    [(("12", "+", "-5"), "7\n"), (("3", "-", "9"), "-6\n"), (("-6", "*", "7"), "-42\n"), (("-13", "/", "4"), "-3\n"), (("-13", "%", "4"), "-1\n"), ((), "\n"), (("1", "+"), "\n")],
    permitidas=("atoi", "printf", "write"), varios=True)
programa("tab_mult",
    "Com um inteiro positivo, mostre as multiplicações dele por 1 até 9. Use o formato 1 x N = resultado e uma quebra de linha em cada linha. Os produtos cabem em int. Com quantidade incorreta de argumentos, escreva só a quebra.",
    "Given one positive integer, print its products with 1 through 9 in the format 1 x N = result, with a newline per line. Products fit an int. With the wrong argument count, print only a newline.",
    [((str(n),), "".join(f"{i} x {n} = {i * n}\n" for i in range(1, 10))) for n in (1, 7, 26)] +
    [((), "\n"), (("3", "5"), "\n")])
programa("fprime",
    "Com um inteiro positivo, mostre sua fatoração em números primos em ordem crescente. Separe os fatores com * e termine com quebra de linha. Para 1, mostre 1. Com quantidade incorreta de argumentos, escreva só a quebra de linha.",
    "Given one positive integer, print its prime factors in increasing order, separated by *, and end with a newline. Print 1 for input 1. With a different argument count, print only a newline.",
    [(("84",), "2*2*3*7\n"), (("97",), "97\n"), (("625",), "5*5*5*5\n"), (("1",), "1\n"), ((), "\n"), (("2", "4"), "\n")],
    permitidas=("printf", "atoi"))
programa("add_prime_sum",
    "Com um inteiro positivo, some todos os números primos menores ou iguais a ele. Imprima o total seguido de quebra de linha. Use 0 quando o argumento não for um inteiro positivo ou a quantidade de argumentos estiver incorreta.",
    "Given one positive integer, add all primes no greater than it. Print the sum and a newline. Use 0 when the input is not a positive integer or the argument count is wrong.",
    [(("11",), "28\n"), (("20",), "77\n"), (("2",), "2\n"), (("1",), "0\n"), (("-4",), "0\n"), (("mar",), "0\n"), ((), "0\n"), (("2", "3"), "0\n")],
    permitidas=("write", "exit"))

funcao("ft_print_numbers",
    "Escreva os números de 0 a 9 na saída padrão, sem separadores nem quebra de linha.",
    "Print the digits from 0 to 9 to standard output without separators or a newline.",
    "void ft_print_numbers(void)", "ft_print_numbers();", [((), "0123456789")], permitidas=("write",))
funcao("ft_putstr",
    "Escreva os bytes da cadeia recebida na saída padrão até o terminador nulo. A função escreve somente os caracteres da cadeia.",
    "Write bytes from the given string to standard output up to the null terminator. Write only the characters of the string.",
    "void ft_putstr(char *str)", "ft_putstr(argv[1]);",
    [(("ola",), "ola"), ((" a\tb\n",), " a\tb\n"), (("",), "")], permitidas=("write",))
funcao("ft_strlen",
    "Conte os bytes antes do terminador nulo e devolva a quantidade. O terminador fica fora da contagem.",
    "Return the number of bytes before the null terminator, excluding the terminator.",
    "int ft_strlen(char *str)", 'printf("%d", ft_strlen(argv[1]));',
    [(("chuva",), "5"), (("",), "0"), (("a b\t",), "4"), (("x" * 128,), "128")])
funcao("ft_strcpy",
    "Copie a origem para o destino, incluindo o terminador nulo, e devolva o ponteiro recebido como destino. Há espaço disponível e as áreas são distintas.",
    "Copy the source into the destination, including the null terminator, and return the original destination pointer. The buffers are disjoint and the destination has sufficient space.",
    "char *ft_strcpy(char *dest, char *src)",
    '''
    char dest[256];
    memset(dest, 'X', sizeof(dest));
    char *result = ft_strcpy(dest, argv[1]);
    printf("%.*s|%d|%d", (int)strlen(argv[1]), dest,
           dest[strlen(argv[1])] == '\\0', result == dest);
    ''',
    [(("lago",), "lago|1|1"), (("",), "|1|1"), (("A B\t",), "A B\t|1|1")])
funcao("ft_strcmp",
    "Compare as duas cadeias byte a byte, tratando os bytes como unsigned char. Devolva um valor negativo, zero ou positivo conforme a ordem lexicográfica. O sinal do resultado é o que importa.",
    "Compare the strings byte by byte as unsigned char. Return a negative value, zero, or a positive value in lexical order. Only the sign of the result matters.",
    "int ft_strcmp(char *s1, char *s2)",
    'int result = ft_strcmp(argv[1], argv[2]); printf("%d", (result > 0) - (result < 0));',
    [(("mar", "mar"), "0"), (("mar", "mares"), "-1"), (("sol", "rio"), "1"), (("", "x"), "-1"), (("x", ""), "1"), (("", ""), "0"), (("á", "a"), "1")])
funcao("ft_atoi",
    "Converta o início de uma cadeia em int. Ignore os espaços em branco iniciais, aceite um sinal opcional e leia os dígitos até o primeiro caractere que não for dígito. Devolva 0 se não houver dígitos. O número convertido cabe em int.",
    "Convert the start of a string to int. Skip leading whitespace, accept one optional sign, and read digits until the first nondigit. Return zero if there are no digits. The converted number fits an int.",
    "int ft_atoi(const char *str)", 'printf("%d", ft_atoi(argv[1]));',
    [((" \t-27fim",), "-27"), (("+0008",), "8"), (("--2",), "0"), (("",), "0"), (("abc4",), "0"), (("2147483647",), "2147483647"), (("-2147483648",), "-2147483648")])
funcao("ft_strdup",
    "Aloque uma nova cadeia com malloc, copie o conteúdo e inclua o terminador nulo. Devolva o endereço da cópia ou NULL se a alocação falhar.",
    "Allocate a new string with malloc, copy the contents including the null terminator, and return the copy or NULL on allocation failure.",
    "char *ft_strdup(char *src)",
    '''
    char *copy = ft_strdup(argv[1]);
    size_t length = strlen(argv[1]);
    if (!copy || copy == argv[1])
        return 1;
    printf("%.*s|%d", (int)length, copy, copy[length] == '\\0');
    free(copy);
    ''',
    [(("ponte",), "ponte|1"), (("",), "|1"), (("a b\t",), "a b\t|1")], permitidas=("malloc",))
funcao("ft_strrev",
    "Inverta os caracteres da cadeia no próprio espaço recebido e devolva o ponteiro original. Preserve o terminador nulo.",
    "Reverse the characters in place and return the original pointer. Preserve the null terminator.",
    "char *ft_strrev(char *str)",
    'char *result = ft_strrev(argv[1]); printf("%s|%d", argv[1], result == argv[1]);',
    [(("porta",), "atrop|1"), (("ab cd",), "dc ba|1"), (("Z",), "Z|1"), (("",), "|1")])
funcao("ft_swap",
    "Troque os valores dos dois inteiros apontados pelos parâmetros. A função não devolve valor.",
    "Swap the integers addressed by the two parameters. The function returns no value.",
    "void ft_swap(int *a, int *b)",
    '''
    int a = atoi(argv[1]), b = atoi(argv[2]);
    ft_swap(&a, &b);
    printf("%d %d", a, b);
    ''',
    [(("17", "-2"), "-2 17"), (("0", "7"), "7 0"), (("3", "3"), "3 3"), (("-2147483648", "2147483647"), "2147483647 -2147483648")])
funcao("max",
    "Receba um vetor de int e seu comprimento. Devolva o maior elemento ou 0 quando o comprimento for zero.",
    "Take an int array and its length. Return the greatest element, or zero when the length is zero.",
    "int max(int *tab, unsigned int len)",
    '''
    int tab[64];
    for (int i = 1; i < argc; ++i)
        tab[i - 1] = (int)strtol(argv[i], NULL, 10);
    printf("%d", max(tab, (unsigned int)(argc - 1)));
    ''',
    [((), "0"), (("-9",), "-9"), (("-7", "-2", "-5"), "-2"), (("3", "0", "22", "7"), "22"), (("8", "8", "1"), "8")])
funcao("is_power_of_2",
    "Devolva 1 se o número for uma potência de dois e 0 nos outros casos. Considere 1 como 2 elevado a zero.",
    "Return 1 if the number is a power of two, and 0 otherwise. Treat 1 as two to the power of zero.",
    "int is_power_of_2(unsigned int n)",
    'printf("%d", is_power_of_2((unsigned int)strtoul(argv[1], NULL, 10)));',
    [((str(n),), resultado) for n, resultado in
        [(0, "0"), (1, "1"), (2, "1"), (6, "0"), (32, "1"), (2147483648, "1"), (4294967295, "0")]])
funcao("print_bits",
    "Mostre os oito bits de um byte, começando pelo mais significativo. Escreva exatamente oito dígitos binários, sem separadores nem quebra de linha.",
    "Print a byte as eight binary digits, most significant bit first, without separators or a newline.",
    "void print_bits(unsigned char octet)", "print_bits((unsigned char)atoi(argv[1]));",
    [((str(n),), f"{n:08b}") for n in (0, 1, 42, 127, 128, 255)], permitidas=("write",))
funcao("reverse_bits",
    "Devolva o byte com a ordem dos oito bits invertida. O bit menos significativo da entrada vira o mais significativo da saída.",
    "Return the byte with all eight bits in reverse order. The least significant input bit is the most significant output bit.",
    "unsigned char reverse_bits(unsigned char octet)",
    'printf("%u", (unsigned int)reverse_bits((unsigned char)atoi(argv[1])));',
    [((str(n),), str(int(f"{n:08b}"[::-1], 2))) for n in (0, 1, 19, 38, 128, 255)])
funcao("swap_bits",
    "Troque as metades de quatro bits do byte e devolva o resultado. A ordem dos bits dentro de cada metade é preservada.",
    "Swap the upper and lower four-bit halves of the byte. Preserve the order of the bits inside each half.",
    "unsigned char swap_bits(unsigned char octet)",
    'printf("%u", (unsigned int)swap_bits((unsigned char)atoi(argv[1])));',
    [((str(n),), str((n >> 4) | ((n & 15) << 4))) for n in (0, 1, 25, 112, 128, 255)])


# Os níveis e a pontuação são os do simulador-base. A primeira dupla de provas
# usa alguns grupos duas vezes para os dez níveis, como no catálogo original.
PERFIS = (
    ("Exam 00", 240, 10, 10, (
        "aff_a ft_countdown ft_print_numbers", "hello maff_alpha",
        "aff_first_param aff_last_param aff_z", "maff_revalpha only_a only_z",
        "ft_strcpy ft_strlen", "repeat_alpha search_and_replace ulstr",
        "first_word ft_putstr ft_swap", "rev_print rot_13 rotone",
    )),
    ("Exam 01", 240, 10, 10, (
        "ft_strcpy ft_strlen repeat_alpha", "search_and_replace ulstr",
        "first_word ft_putstr ft_swap", "rev_print rot_13 rotone",
        "ft_atoi ft_strdup inter", "last_word reverse_bits swap_bits union",
        "alpha_mirror do_op ft_strcmp ft_strrev", "is_power_of_2 max print_bits wdmatch",
    )),
    ("Exam 02", 240, 10, 10, (
        "aff_a ft_countdown", "do_op first_word ft_print_numbers ft_strrev max wdmatch",
        "ft_strlen repeat_alpha", "rev_print rot_13", "rotone search_and_replace",
        "inter ulstr", "last_word union", "alpha_mirror wdmatch",
        "add_prime_sum epur_str", "expand_str paramsum",
    )),
    ("Exame final", 480, 6, 17, (
        "aff_a ft_countdown", "first_word ft_print_numbers", "ft_strlen repeat_alpha",
        "rev_print rot_13", "rotone search_and_replace", "do_op ulstr",
        "inter last_word", "union wdmatch", "alpha_mirror print_bits",
        "reverse_bits swap_bits", "ft_putstr ft_strcpy", "ft_atoi ft_swap",
        "ft_strcmp ft_strdup", "ft_strrev is_power_of_2", "max only_a",
        "fprime rstr_capitalizer", "rostring tab_mult",
    )),
)
