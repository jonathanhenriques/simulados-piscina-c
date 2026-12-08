"""Enunciados e casos de teste escritos para o simulado."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Caso:
    entrada: tuple[str, ...]
    saida: bytes
    stdin: bytes | None = None
    argv0: str | None = None
    arquivos: tuple[tuple[str, str], ...] = ()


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
    obrigatorios: tuple[str, ...] = ()
    anexo: tuple[str, str] | None = None
    preludio: str = ""
    argv0: str | None = None
    normalizacao: str | None = None
    arquivo_entrega: str | None = None

    @property
    def arquivo(self):
        return None if self.varios_arquivos else self.arquivo_entrega or f"{self.nome}.c"


BANCO = {}


ITEM = ("item.h", """#ifndef ITEM_H
#define ITEM_H
struct s_item {
    int valor;
    struct s_item *proximo;
};
#endif
""")


FORMATOS_DE_TESTE = {
    "contar_com_filtro": (
        "p seleciona o filtro de pares e n seleciona o de negativos. O teste mostra a contagem de resultados válidos | o número de chamadas ao filtro.",
        "p selects the even-number filter and n selects the negative-number filter. The grader shows the matching count | the number of callback calls.",
    ),
    "combinar_valores": (
        "s seleciona soma, m seleciona multiplicação e j seleciona a operação a * 10 + b. O valor seguinte é o acumulador inicial.",
        "s selects addition, m selects multiplication, and j selects a * 10 + b. The following value is the starting accumulator.",
    ),
}


def caso(args, saida, stdin=None):
    return Caso(args, saida.encode("ascii"), None if stdin is None else stdin.encode("ascii"))


def programa(nome, pt, en, exemplos, *, permitidas=("write",), varios=False, obrigatorios=(), banco=BANCO):
    banco[nome] = Exercicio(
        nome, pt, en, permitidas, tuple(caso(*exemplo) for exemplo in exemplos),
        varios_arquivos=varios, obrigatorios=obrigatorios,
    )


def funcao(nome, pt, en, prototipo, corpo, exemplos, *, permitidas=(), anexo=None, preludio="", banco=BANCO):
    banco[nome] = Exercicio(
        nome, pt, en, permitidas, tuple(caso(*exemplo) for exemplo in exemplos),
        prototipo, corpo, anexo=anexo, preludio=preludio,
    )


programa("etiqueta_curta",
    "Receba uma cadeia ASCII. Escreva até seus três primeiros caracteres e termine com uma quebra de linha. Sem exatamente um argumento, escreva só a quebra.",
    "With one ASCII string, print up to its first three characters and then a newline. With any other argument count, print only a newline.",
    [(("lua cheia",), "lua\n"), (("oi",), "oi\n"), (("",), "\n"), ((), "\n"), (("a", "b"), "\n")])
programa("entre_maiusculas",
    "Receba uma cadeia ASCII. Escreva suas letras maiúsculas na ordem em que aparecem e termine com uma quebra de linha. Sem exatamente um argumento, escreva só a quebra.",
    "With one ASCII string, print its uppercase letters in order and end with a newline. With any other argument count, print only a newline.",
    [(("aCa-Fe",), "CF\n"), (("AZ",), "AZ\n"), (("123",), "\n"), ((), "\n")])
funcao("maior_bloco",
    "Devolva o comprimento da maior sequência consecutiva de um mesmo caractere na cadeia. Devolva 0 para uma cadeia vazia.",
    "Return the length of the longest consecutive run of the same character. Return zero for an empty string.",
    "unsigned int maior_bloco(const char *s)", 'printf("%u", maior_bloco(argv[1]));',
    [(("aabbba",), "3"), (("aaaa",), "4"), (("abca",), "1"), (("",), "0")])
funcao("bits_em_comum",
    "Devolva quantos bits têm valor 1 na mesma posição nos dois bytes.",
    "Return the number of bit positions at which both bytes contain 1.",
    "unsigned int bits_em_comum(unsigned char a, unsigned char b)",
    'printf("%u", bits_em_comum((unsigned char)atoi(argv[1]), (unsigned char)atoi(argv[2])));',
    [(("12", "10"), "1"), (("255", "128"), "1"), (("0", "255"), "0"), (("255", "255"), "8")])
funcao("lista_soma_ate",
    "Some os valores dos nós até encontrar um nó com o valor de parada. Exclua esse nó da soma. Se ele não aparecer, some a lista inteira. A lista pode estar vazia e a soma cabe em int.",
    "Sum node values until a node has the given stop value, excluding that node. Sum the whole list if the value is absent. The list can be empty and the sum fits an int.",
    "int lista_soma_ate(const struct s_item *inicio, int parada)",
    """
    struct s_item itens[8];
    for (int i = 2; i < argc; ++i)
        itens[i-2] = (struct s_item){atoi(argv[i]), i+1 < argc ? &itens[i-1] : NULL};
    printf("%d", lista_soma_ate(argc > 2 ? itens : NULL, atoi(argv[1])));
    """,
    [(("5", "2", "3", "5", "9"), "5"), (("2", "2", "9"), "0"),
     (("9", "-2", "3"), "1"), (("5",), "0")],
    anexo=ITEM)


programa("linha_de_onda",
    "Escreva uma linha com três tils alternados com pontos. Comece e termine pelo til e acrescente uma quebra de linha.",
    "Print three tildes separated by periods. Start and end with a tilde, then append a newline.",
    [((), "~.~.~\n")])
programa("duas_bordas",
    "Com um argumento não vazio, escreva seu primeiro e último byte separados por dois-pontos. Com um único byte, repita esse byte nos dois lados. Termine com uma quebra de linha. Sem exatamente um argumento não vazio, escreva só a quebra.",
    "With one nonempty argument, print its first and last byte separated by a colon. Repeat the same byte for a one-byte argument. End with a newline. Otherwise print only the newline.",
    [(("lua",), "l:a\n"), (("x",), "x:x\n"), (("",), "\n"), ((), "\n"), (("ab", "cd"), "\n")])
programa("ler_posicoes_pares",
    "Com um argumento ASCII, copie os bytes nas posições 0, 2, 4 e assim por diante. Termine com uma quebra. Se houver outra quantidade de argumentos, escreva só a quebra.",
    "With one ASCII argument, print bytes at indices 0, 2, 4, and so on. End with a newline. With a different argument count, print only the newline.",
    [(("abcdef",), "ace\n"), (("a b c",), "abc\n"), (("z",), "z\n"), (("",), "\n"), ((), "\n")])
programa("separar_por_virgulas",
    "Com um argumento ASCII, copie seu conteúdo e escreva uma quebra de linha no lugar de cada vírgula. Acrescente uma quebra no fim. Preserve os demais bytes, inclusive espaços. Com quantidade incorreta de argumentos, escreva apenas uma quebra.",
    "With one ASCII argument, copy it with a newline in place of every comma. Append a final newline. Preserve all other bytes, including spaces. With the wrong argument count, print only one newline.",
    [(("sol,lua, mar",), "sol\nlua\n mar\n"), (("a,,b,",), "a\n\nb\n\n"), (("",), "\n"), ((), "\n")])
programa("faixas_de_sinal",
    "Receba inteiros decimais que cabem em int. Para cada argumento, escreva P se for positivo, N se for negativo ou Z se for zero. Escreva as letras sem separadores e termine com quebra de linha.",
    "Read decimal integers that fit an int. Emit P for positive, N for negative, and Z for zero. Write the letters without separators and end with a newline.",
    [(("7", "-9", "0"), "PNZ\n"), (("-0", "+1"), "ZP\n"), ((), "\n")],
    permitidas=("write",))
programa("intercalar_textos",
    """Escreva um programa que receba dois textos pela linha de comando.
O nome do programa não é um dos textos. Cada texto pode estar vazio e
contém apenas caracteres ASCII (um byte por caractere).

1. Escreva o primeiro caractere do primeiro texto, depois o primeiro
   caractere do segundo texto. Continue alternando nessa ordem.
2. Ao chegar ao fim de um texto, escreva os caracteres que ainda
   restam no outro, na ordem original.
3. Depois de copiar os textos, acrescente uma quebra de linha.
   Preserve os espaços dos textos e não insira separadores.

Por exemplo, com "abc" e "12", escreva a, 1, b, 2 e c, nessa ordem.
A saída fica "a1b2c" seguida de uma quebra de linha.
Com "" e "rio", a saída é "rio" seguida de uma quebra de linha.
Com uma quantidade diferente de dois textos, escreva apenas a quebra de linha.""",
    """Write a program that takes two strings from the command line.
The program name does not count as a string. Each string may be empty
and contains only ASCII characters (one byte per character).

1. Write the first character of the first string, then the first
   character of the second string. Continue alternating in that order.
2. When one string ends, write the remaining characters from the
   other string in their original order.
3. After copying the strings, append one newline. Preserve spaces
   already present in the strings and do not insert separators.

For example, with "abc" and "12", write a, 1, b, 2, and c in that order.
The output is "a1b2c" followed by a newline.
With "" and "rio", the output is "rio" followed by a newline.
If there are fewer or more than two strings, write only a newline.""",
    [(("abc", "12"), "a1b2c\n"), (("A", "123"), "A123\n"), (("", "rio"), "rio\n"), ((), "\n")])
programa("contar_sinais_iguais",
    "Cada argumento contém um inteiro decimal válido. Conte quantos pares de vizinhos pertencem à mesma classe de sinal. Zero é uma classe distinta. Mostre o total e uma quebra de linha.",
    "Each argument is a valid decimal integer. Count adjacent pairs in the same sign class, treating zero as its own class. Print the count and a newline.",
    [(("1", "2", "0", "0", "-1", "-2"), "3\n"), (("2", "0", "-2"), "0\n"),
     (("-4", "-3", "-2"), "2\n"), (("7",), "0\n"), ((), "0\n")],
    permitidas=("write",))
programa("repetir_marcas",
    "Com um argumento formado por dígitos de 0 a 9, escreva, para cada dígito, essa quantidade de asteriscos e uma quebra de linha. Um zero produz uma linha vazia. Sem exatamente um argumento, escreva só uma quebra. Uma cadeia vazia produz saída vazia.",
    "With one argument containing only decimal digits, print that many asterisks and a newline per digit. Zero yields an empty line. With the wrong argument count, print one newline. An empty string yields empty output.",
    [(("203",), "**\n\n***\n"), (("1",), "*\n"), (("9",), "*********\n"), (("",), ""), ((), "\n")])

funcao("trocar_extremos",
    "Troque o primeiro e o último byte da cadeia dentro do próprio vetor. Cadeias vazias ou de um byte permanecem iguais. O teste mostra a cadeia resultante.",
    "Swap the first and last byte of a string in place. Empty and one-byte strings stay as they are. The grader prints the resulting string.",
    "void trocar_extremos(char *s)", 'trocar_extremos(argv[1]); printf("%s",argv[1]);',
    [(("casa",), "aasc"), (("ab",), "ba"), (("z",), "z"), (("",), "")])
funcao("contar_palavras",
    "Conte quantas palavras existem na cadeia. Uma palavra é uma sequência não vazia de bytes delimitada por espaço, tabulação ou pelos extremos da cadeia.",
    "Count the words in the string. A word is a nonempty run of bytes delimited by a space, a tab, or either end of the string.",
    "unsigned int contar_palavras(const char *s)", 'printf("%u",contar_palavras(argv[1]));',
    [(("  sol\tlua mar ",), "3"), (("um",), "1"), ((" \t ",), "0"), (("",), "0")])
funcao("contar_trocas_de_caixa",
    "Conte quantas vezes duas letras ASCII vizinhas têm caixas diferentes. Separe as sequências de letras sempre que houver outro caractere.",
    "Count adjacent ASCII letter pairs with opposite case. Nonletter bytes break runs of letters.",
    "unsigned int contar_trocas_de_caixa(const char *s)", 'printf("%u",contar_trocas_de_caixa(argv[1]));',
    [(("aBcD",), "3"), (("a B",), "0"), (("ABc-deF",), "2"), (("",), "0")])
funcao("indice_depois",
    "Procure o caractere a partir do índice indicado, que começa em zero e é inclusivo. Devolva -1 quando ele não aparecer nessa parte da cadeia ou quando início for maior ou igual ao comprimento. O caractere procurado nunca é o terminador nulo.",
    "Look for the character starting at the inclusive zero-based index. Return -1 when it is absent from that suffix or the start is at or past the string length. The target is never the null terminator.",
    "int indice_depois(const char *s, unsigned int inicio, char procurado)",
    'printf("%d",indice_depois(argv[1],(unsigned int)atoi(argv[2]),argv[3][0]));',
    [(("banana", "2", "a"), "3"), (("banana", "3", "a"), "3"), (("a", "1", "a"), "-1"),
     (("x", "15", "x"), "-1"), (("", "0", "a"), "-1")])
funcao("comprimir_vizinhos",
    "Em cada sequência de bytes iguais e consecutivos, mantenha só o primeiro. Faça a mudança no mesmo vetor, preserve o terminador nulo e devolva o novo comprimento. O teste mostra o comprimento seguido da cadeia.",
    "Keep only the first byte of each consecutive run of identical bytes. Modify the buffer in place, preserve the null terminator, and return its new length. The grader shows the length then the string.",
    "unsigned int comprimir_vizinhos(char *s)",
    'unsigned int n=comprimir_vizinhos(argv[1]); printf("%u|%s",n,argv[1]);',
    [(("aaabbcca",), "4|abca"), (("aaa",), "1|a"), (("ababa",), "5|ababa"), (("",), "0|")])
funcao("troca_de_nibbles_iguais",
    "Conte quantas das quatro posições têm o mesmo bit nas duas metades do byte. Compare o bit 7 com o 3, o 6 com o 2, o 5 com o 1 e o 4 com o 0.",
    "Count matching bit positions in the two halves of a byte. Compare bit 7 with 3, 6 with 2, 5 with 1, and 4 with 0.",
    "unsigned int troca_de_nibbles_iguais(unsigned char octeto)",
    'printf("%u",troca_de_nibbles_iguais((unsigned char)atoi(argv[1])));',
    [(("0",), "4"), (("165",), "0"), (("51",), "4"), (("18",), "2"), (("128",), "3")])
funcao("balancear_parenteses",
    "Devolva 1 se toda abertura de parêntese tiver um fechamento posterior e nenhum fechamento aparecer sem uma abertura correspondente. Ignore outros caracteres. A cadeia vazia é válida.",
    "Return 1 if every opening parenthesis has a later matching close and no closing parenthesis lacks a preceding match. Ignore other characters. The empty string is valid.",
    "int balancear_parenteses(const char *s)", 'printf("%d",balancear_parenteses(argv[1]));',
    [(("x(a(b)c)d",), "1"), ((")(",), "0"), (("((a)",), "0"), (("a())",), "0"), (("",), "1")])
funcao("reduzir_fracao",
    "Simplifique a fração apontada pelos dois parâmetros. Mantenha o valor da fração e deixe o denominador positivo. O denominador recebido é diferente de zero e os valores estão entre -1000 e 1000. O teste mostra numerador e denominador finais.",
    "Reduce the fraction through the pointers. Preserve its value and make its denominator positive. The input denominator is nonzero and both values are between -1000 and 1000. The grader prints the resulting numerator and denominator.",
    "void reduzir_fracao(int *numerador, int *denominador)",
    'int a=atoi(argv[1]),b=atoi(argv[2]); reduzir_fracao(&a,&b); printf("%d/%d",a,b);',
    [(("18", "24"), "3/4"), (("5", "-10"), "-1/2"), (("-4", "-6"), "2/3"), (("0", "-7"), "0/1"), (("2", "3"), "2/3")])
funcao("segundo_distinto",
    "Ache o segundo maior valor distinto do vetor. Se existir, escreva-o através de saida e devolva 1. Se houver menos de dois valores distintos, devolva 0 e preserve o conteúdo de saida.",
    "Find the second greatest distinct array value. On success, store it through out and return 1. With fewer than two distinct values, return 0 and leave out untouched.",
    "int segundo_distinto(const int *v, unsigned int n, int *saida)",
    '''
    int v[16], r=77;
    for (int i=1;i<argc;i++) v[i-1]=atoi(argv[i]);
    int ok=segundo_distinto(v,(unsigned int)(argc-1),&r);
    printf("%d|%d",ok,r);
    ''',
    [(("1", "4", "2", "4"), "1|2"), (("-5", "-2", "-4"), "1|-4"),
     (("3", "3"), "0|77"), ((), "0|77"), (("6", "1"), "1|1")])
funcao("maior_soma_janela",
    "Encontre a maior soma de k elementos consecutivos no vetor. Com k igual a zero ou maior que n, devolva zero. Toda soma de uma janela válida cabe em int.",
    "Find the greatest sum of k consecutive elements. Return zero when k is zero or exceeds n. Each valid window sum fits an int.",
    "int maior_soma_janela(const int *v, unsigned int n, unsigned int k)",
    '''
    int v[16];
    for (int i=2;i<argc;i++) v[i-2]=atoi(argv[i]);
    printf("%d",maior_soma_janela(v,(unsigned int)(argc-2),(unsigned int)atoi(argv[1])));
    ''',
    [(("2", "1", "6", "-4", "9"), "7"), (("2", "-7", "-2", "-3"), "-5"),
     (("1", "1", "5", "3"), "5"), (("3", "2"), "0"), (("0", "9"), "0")])
funcao("recuar_vetor",
    "Rotacione o vetor k posições para a esquerda, modificando os elementos no próprio vetor. Quando k for maior ou igual a n, use o deslocamento equivalente. Para vetor vazio, não faça alterações. O teste mostra os valores separados por espaços.",
    "Rotate the array left by k positions in place. For k at least n, use the equivalent smaller rotation. Leave an empty array alone. The grader prints space-separated values.",
    "void recuar_vetor(int *v, unsigned int n, unsigned int k)",
    '''
    int v[16];
    for (int i=2;i<argc;i++) v[i-2]=atoi(argv[i]);
    recuar_vetor(v,(unsigned int)(argc-2),(unsigned int)atoi(argv[1]));
    for (int i=0;i<argc-2;i++) printf(i ? " %d" : "%d",v[i]);
    ''',
    [(("2", "4", "7", "2", "9"), "2 9 4 7"), (("7", "1", "2", "3"), "2 3 1"),
     (("1",), ""), (("0", "5", "-4"), "5 -4")])
funcao("copiar_sem_algarismos",
    "Aloque uma nova cadeia com os bytes que não são dígitos decimais. Preserve a ordem e a entrada. Inclua o terminador nulo, mesmo com resultado vazio. Devolva NULL se a alocação falhar.",
    "Allocate a new string containing the bytes that are not decimal digits. Preserve order and leave the input untouched. Include the null terminator even for an empty result. Return NULL on allocation failure.",
    "char *copiar_sem_algarismos(const char *s)",
    '''
    char original[64];
    strcpy(original,argv[1]);
    char *r=copiar_sem_algarismos(argv[1]);
    if (!r || r==argv[1] || strcmp(original,argv[1])) return 1;
    printf("%s",r);
    free(r);
    ''',
    [(("r4d1o",), "rdo"), (("0123",), ""), (("p q",), "p q"), (("",), "")], permitidas=("malloc",))
