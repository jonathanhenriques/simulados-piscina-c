"""Exercícios autorais organizados pelas habilidades dos módulos de C."""
from functools import partial

from .banco import ITEM, funcao, programa
from .novos_desafios import EXTRAS_NOVOS, NOVOS_POR_TEMA


BANCO = {}
programa = partial(programa, banco=BANCO)
funcao = partial(funcao, banco=BANCO)

programa("barras_em_tres_linhas",
    "Escreva três linhas compostas por 2, 4 e 6 caracteres #, respectivamente. Termine cada linha com uma quebra de linha.",
    "Print three lines containing 2, 4, and 6 # characters respectively. End each line with a newline.",
    [((), "##\n####\n######\n")])
funcao("desenhar_degraus",
    "Escreva uma escada de asteriscos com n linhas. Na primeira use um asterisco. Some um asterisco a cada linha. Cada linha termina com uma quebra. Para zero, a saída fica vazia.",
    "Print an asterisk staircase with n rows, increasing from one asterisk by one per row. End each row with a newline. For zero, leave stdout empty.",
    "void desenhar_degraus(unsigned int n)", "desenhar_degraus((unsigned int)atoi(argv[1]));",
    [(("2",), "*\n**\n"), (("0",), ""), (("4",), "*\n**\n***\n****\n")], permitidas=("write",))

funcao("limitar_valor",
    "Ajuste, pelo ponteiro, um inteiro para que fique no intervalo fechado [menor, maior]. O limite inferior é menor ou igual ao superior.",
    "Mutate the pointed-to integer so it stays within the inclusive interval [lower, upper]. The lower bound is no greater than the upper bound.",
    "void limitar_valor(int *valor, int menor, int maior)",
    'int n = atoi(argv[1]); limitar_valor(&n, atoi(argv[2]), atoi(argv[3])); printf("%d", n);',
    [(("-9", "-2", "7"), "-2"), (("10", "-2", "7"), "7"), (("4", "-2", "7"), "4"), (("9", "3", "3"), "3")])
funcao("deslocar_tres",
    "Rotacione três inteiros em endereços distintos. O primeiro recebe o valor do segundo, o segundo recebe o do terceiro e o terceiro recebe o valor inicial do primeiro.",
    "Rotate three integers in distinct locations. First takes second, second takes third, and third takes the original first.",
    "void deslocar_tres(int *a, int *b, int *c)",
    'int a=atoi(argv[1]), b=atoi(argv[2]), c=atoi(argv[3]); deslocar_tres(&a,&b,&c); printf("%d %d %d",a,b,c);',
    [(("1", "2", "3"), "2 3 1"), (("-5", "5", "0"), "5 0 -5"), (("2", "2", "2"), "2 2 2")])

funcao("apagar_tracos",
    "Remova todo hífen da cadeia no próprio vetor e devolva quantos hífens foram removidos. Mantenha a ordem dos demais caracteres e o terminador nulo. O teste mostra a contagem seguida do texto resultante.",
    "Remove every hyphen from the string in place and return the number removed. Keep the order of the remaining characters and the null terminator. The grader displays the count followed by the resulting text.",
    "int apagar_tracos(char *s)",
    'int n=apagar_tracos(argv[1]); printf("%d|%s",n,argv[1]);',
    [(("a--b-c",), "3|abc"), (("----",), "4|"), (("abc",), "0|abc"), (("",), "0|")])
funcao("mascarar_digitos",
    "Substitua cada dígito ASCII por # na cadeia recebida. Devolva quantas substituições ocorreram. O teste mostra a contagem seguida do texto resultante.",
    "Replace each ASCII digit with # in the supplied string and return the number of replacements. The grader displays the count followed by the resulting text.",
    "int mascarar_digitos(char *s)",
    'int n=mascarar_digitos(argv[1]); printf("%d|%s",n,argv[1]);',
    [(("Rua 17",), "2|Rua ##"), (("0-9",), "2|#-#"), (("#",), "0|#"), (("",), "0|")])

funcao("prefixo_comum",
    "Devolva quantos caracteres iguais as duas cadeias têm consecutivamente a partir do início.",
    "Return how many consecutive characters the two strings share from their beginning.",
    "unsigned int prefixo_comum(const char *a, const char *b)", 'printf("%u", prefixo_comum(argv[1],argv[2]));',
    [(("casa", "casulo"), "3"), (("abc", "abc"), "3"), (("abc", "ab"), "2"), (("", "a"), "0"), (("mar", "rio"), "0")])
funcao("juntar_limitado",
    "Anexe texto a dest até o limite da capacidade total. Preserve o que já existe em dest e deixe espaço para o terminador nulo. A capacidade é positiva e dest contém uma cadeia válida. Devolva quantos caracteres foram acrescentados. O teste mostra a contagem e o texto.",
    "Append text to dest within its total capacity. Preserve the existing destination text and leave space for the null byte. Capacity is positive and dest holds a valid string. Return the number of appended characters. The grader shows the count and resulting text.",
    "unsigned int juntar_limitado(char *dest, const char *src, unsigned int capacidade)",
    '''
    char dest[32];
    strcpy(dest,argv[1]);
    unsigned int n=juntar_limitado(dest, argv[2], (unsigned int)atoi(argv[3]));
    printf("%u|%s",n,dest);
    ''',
    [(("sol", "lua", "6"), "2|sollu"), (("", "abcd", "3"), "2|ab"),
     (("sol", "lua", "4"), "0|sol"), (("a", "", "4"), "0|a")])

funcao("digito_final",
    "Devolva o valor do último dígito ASCII encontrado na cadeia. Se não houver dígitos, devolva -1.",
    "Return the numeric value of the last ASCII digit in the string. Return -1 if there are no digits.",
    "int digito_final(const char *s)", 'printf("%d",digito_final(argv[1]));',
    [(("r9d3c",), "3"), (("zero0",), "0"), (("",), "-1"), (("casa",), "-1")])
funcao("somar_digitos",
    "Some os dígitos da representação decimal do número não negativo recebido. Para zero, devolva 0.",
    "Sum the digits of the nonnegative input's decimal representation. Return zero for zero.",
    "unsigned int somar_digitos(unsigned int n)",
    'printf("%u",somar_digitos((unsigned int)strtoul(argv[1],NULL,10)));',
    [(("4092",), "15"), (("100",), "1"), (("0",), "0"), (("4294967295",), "57")])

funcao("somar_ate_limite",
    "Some os múltiplos positivos de passo até o limite inclusive. O passo é positivo e o resultado cabe em unsigned int.",
    "Sum the positive multiples of step up to and including the limit. Step is positive and the result fits unsigned int.",
    "unsigned int somar_ate_limite(unsigned int passo, unsigned int limite)",
    'printf("%u",somar_ate_limite((unsigned int)atoi(argv[1]),(unsigned int)atoi(argv[2])));',
    [(("3", "9"), "18"), (("4", "9"), "12"), (("9", "2"), "0"), (("1", "0"), "0")])
funcao("caminhos_degraus",
    "Conte quantas sequências de passos de 1 ou 2 degraus chegam exatamente ao degrau n. Para n igual a zero há uma sequência vazia. A entrada está entre 0 e 20.",
    "Count the sequences of one- or two-step moves that reach exactly step n. For zero there is one empty sequence. The input is between 0 and 20.",
    "unsigned int caminhos_degraus(unsigned int n)",
    'printf("%u",caminhos_degraus((unsigned int)atoi(argv[1])));',
    [(("0",), "1"), (("1",), "1"), (("4",), "5"), (("10",), "89")])

programa("iniciais_dos_argumentos",
    "Escreva o primeiro byte de cada argumento não vazio, na ordem fornecida e sem separadores. Termine com uma quebra de linha, inclusive quando não houver iniciais.",
    "Print the first byte of every nonempty argument in order, without separators. Always finish with a newline.",
    [(("sol", "", "lua"), "sl\n"), (("  casa", "Nuvem"), " N\n"), (("",), "\n"), ((), "\n")])
programa("separadores_de_argumentos",
    "Escreva todos os argumentos na ordem fornecida, com o caractere | entre eles. Argumentos vazios continuam fazendo parte da sequência. Termine com uma quebra de linha.",
    "Print all arguments in order, separating them with |. Empty arguments remain part of the sequence. Finish with a newline.",
    [(("a", "", "b"), "a||b\n"), (("", ""), "|\n"), (("um",), "um\n"), ((), "\n")])

funcao("duplicar_invertido",
    "Aloque uma nova cadeia e copie os caracteres da entrada em ordem inversa. Inclua o terminador nulo, preserve a entrada e devolva NULL se a alocação falhar.",
    "Allocate a new string and copy the input characters in reverse order. Include the null terminator, leave input intact, and return NULL on allocation failure.",
    "char *duplicar_invertido(const char *s)",
    '''
    char original[64];
    strcpy(original,argv[1]);
    char *r=duplicar_invertido(argv[1]);
    if (!r || r == argv[1] || strcmp(original,argv[1])) return 1;
    printf("%s",r);
    free(r);
    ''',
    [(("rua",), "aur"), (("a b",), "b a"), (("x",), "x"), (("",), "")], permitidas=("malloc",))
funcao("faixa_par",
    "Aloque um vetor com os inteiros pares no intervalo fechado [a, b] em ordem crescente. Escreva a quantidade em tamanho. Se o intervalo estiver vazio, se não houver pares ou se a alocação falhar, escreva zero e devolva NULL. Os extremos vão de -1000 a 1000. O teste mostra a quantidade seguida dos elementos.",
    "Allocate an array containing the even integers in [a, b] in ascending order, and write the count to length. For an empty range, no even numbers, or allocation failure, write zero and return NULL. The endpoints are between -1000 and 1000. The grader prints the count then the elements.",
    "int *faixa_par(int a, int b, int *tamanho)",
    '''
    int n = -1;
    int *v=faixa_par(atoi(argv[1]),atoi(argv[2]),&n);
    if (n < 0 || n > 16 || (!v && n) || (v && !n)) return 1;
    printf("%d",n);
    for (int i=0; i<n; ++i) printf(" %d",v[i]);
    free(v);
    ''',
    [(("-3", "3"), "3 -2 0 2"), (("4", "4"), "1 4"), (("3", "3"), "0"), (("5", "2"), "0")],
    permitidas=("malloc",))

PONTO = ("ponto.h", """#ifndef PONTO_H
#define PONTO_H
struct s_ponto { int x; int y; };
#endif
""")
funcao("quadrante_ponto",
    "Receba um ponto definido no anexo ponto.h. Devolva 1 para (+,+), 2 para (-,+), 3 para (-,-), 4 para (+,-) e 0 quando x ou y for zero.",
    "Use the point defined in ponto.h. Return 1 for (+,+), 2 for (-,+), 3 for (-,-), 4 for (+,-), and zero when either coordinate is zero.",
    "int quadrante_ponto(struct s_ponto p)",
    'struct s_ponto p={atoi(argv[1]),atoi(argv[2])}; printf("%d",quadrante_ponto(p));',
    [(("2", "3"), "1"), (("-2", "3"), "2"), (("-2", "-3"), "3"), (("2", "-3"), "4"), (("2", "0"), "0")],
    anexo=PONTO)
funcao("mover_ponto",
    "Some dx e dy, respectivamente, às coordenadas do ponto passado por ponteiro. Veja a estrutura fornecida em ponto.h.",
    "Add dx and dy to the pointed-to point's x and y coordinates respectively. See the structure supplied in ponto.h.",
    "void mover_ponto(struct s_ponto *p, int dx, int dy)",
    'struct s_ponto p={atoi(argv[1]),atoi(argv[2])}; mover_ponto(&p,atoi(argv[3]),atoi(argv[4])); printf("%d %d",p.x,p.y);',
    [(("2", "3", "-2", "4"), "0 7"), (("0", "0", "-7", "-5"), "-7 -5"), (("1", "2", "0", "0"), "1 2")],
    anexo=PONTO)

programa("relatorio_de_pares",
    "Seu programa recebe inteiros válidos e mostra quantos são pares, seguido de uma quebra. Entregue main.c com o programa, par.c com int eh_par(int n) e par.h com sua declaração. Use essa função para verificar cada argumento.",
    "Print how many input integers are even, then a newline. Submit main.c for the program, par.c implementing int eh_par(int n), and par.h declaring it. Use the function for every argument.",
    [(("2", "6", "-3", "0"), "3\n"), (("-8", "1"), "1\n"), ((), "0\n")],
    permitidas=("write",), varios=True, obrigatorios=("main.c", "par.c", "par.h"))
programa("painel_de_sinais",
    "Mostre um caractere por inteiro recebido. Use + para positivo, - para negativo e 0 para zero. Termine com quebra de linha. Entregue main.c, sinal.c com char sinal(int n) e sinal.h com a declaração. Use a função para cada argumento.",
    "Print one character per input integer. Use + for positive, - for negative, and 0 for zero. End with a newline. Submit main.c, sinal.c implementing char sinal(int n), and sinal.h declaring it. Use the function for every argument.",
    [(("5", "-2", "0", "1"), "+-0+\n"), (("-2", "-3"), "--\n"), ((), "\n")],
    permitidas=("write",), varios=True, obrigatorios=("main.c", "sinal.c", "sinal.h"))

programa("contar_linhas_stdin",
    "Leia a entrada padrão até o fim e conte quantas vezes aparece o byte de quebra de linha. Imprima a contagem e uma quebra de linha. Uma última linha sem quebra não acrescenta à contagem.",
    "Read standard input to EOF and count newline bytes. Print the count and a newline. A final unterminated line adds nothing to the count.",
    [((), "2\n", "a\nb\nc"), ((), "0\n", ""), ((), "0\n", "sem quebra"), ((), "3\n", "\n\n\n"), ((), "900\n", "x" * 8192 + "\n" * 900)],
    permitidas=("read", "write"))
programa("normalizar_tabs_stdin",
    "Copie a entrada padrão para a saída padrão até o fim. Substitua cada byte de tabulação por dois espaços. Preserve todos os outros bytes, inclusive as quebras de linha.",
    "Copy standard input to standard output until EOF. Replace each tab byte with two spaces. Preserve every other byte, including newlines.",
    [((), "a  b\n  c", "a\tb\n\tc"), ((), "", ""), ((), "\n", "\n"), ((), "x    y", "x\t\ty"), ((), "a  " * 3000, "a\t" * 3000)],
    permitidas=("read", "write"))

funcao("contar_com_filtro",
    "Chame aceita uma vez por elemento do vetor. Devolva quantos elementos produziram resultado diferente de zero. Para um vetor vazio, devolva 0.",
    "Call accepts once for each element and return how many calls yield nonzero. Return zero for an empty array.",
    "unsigned int contar_com_filtro(const int *v, unsigned int n, int (*aceita)(int))",
    '''
    int v[16];
    for (int i=2;i<argc;++i) v[i-2]=atoi(argv[i]);
    unsigned int resultado=contar_com_filtro(v,(unsigned int)(argc-2),argv[1][0]=='p'?par:negativo);
    printf("%u|%u",resultado,chamadas);
    ''',
    [(("p", "2", "3", "-4"), "2|3"), (("n", "0", "-2", "4", "-1"), "2|4"), (("p",), "0|0")],
    preludio="static unsigned int chamadas; static int par(int n){++chamadas;return n%2==0;} static int negativo(int n){++chamadas;return n<0;}")
funcao("combinar_valores",
    "Comece com inicial e chame operar para atualizar o acumulador com cada elemento na ordem do vetor. Devolva o acumulador. Para um vetor vazio, devolva inicial.",
    "Start at initial and apply the callback to the accumulator and each array element in order. Return the accumulator, or initial for an empty array.",
    "int combinar_valores(const int *v, unsigned int n, int inicial, int (*operar)(int,int))",
    '''
    int v[16];
    for (int i=3;i<argc;++i) v[i-3]=atoi(argv[i]);
    printf("%d",combinar_valores(v,(unsigned int)(argc-3),atoi(argv[2]),argv[1][0]=='m'?multiplica:argv[1][0]=='j'?juntar:soma));
    ''',
    [(("s", "2", "4", "-3"), "3"), (("m", "2", "4", "-3"), "-24"),
     (("s", "-4"), "-4"), (("m", "1", "8", "0"), "0"), (("j", "1", "2", "3", "4"), "1234")],
    preludio="static int soma(int a,int b){return a+b;} static int multiplica(int a,int b){return a*b;} static int juntar(int a,int b){return a*10+b;}")

LISTA = """
    struct s_item itens[16];
    for (int i={inicio}; i<argc; ++i)
        itens[i-{inicio}] = (struct s_item){{atoi(argv[i]), i+1<argc ? &itens[i-{inicio}+1] : NULL}};
"""
funcao("contar_pares_lista",
    "Devolva quantos nós da lista definida em item.h têm valor par. A lista não tem ciclo e pode estar vazia.",
    "Return the number of nodes with even values in the list from item.h. The list is acyclic and can be empty.",
    "unsigned int contar_pares_lista(const struct s_item *inicio)",
    LISTA.format(inicio=1) + 'printf("%u",contar_pares_lista(argc>1?itens:NULL));',
    [(("5", "0", "-2", "3"), "2"), (("2", "6"), "2"), (("3",), "0"), ((), "0")], anexo=ITEM)
funcao("ultima_ocorrencia_lista",
    "Devolva o índice da última ocorrência do valor na lista de item.h. O primeiro índice é zero. Se o valor não aparecer, devolva -1.",
    "Return the zero-based index of the final occurrence of the requested value in the list from item.h. Return -1 if it is absent.",
    "int ultima_ocorrencia_lista(const struct s_item *inicio, int valor)",
    LISTA.format(inicio=2) + 'printf("%d",ultima_ocorrencia_lista(argc>2?itens:NULL,atoi(argv[1])));',
    [(("7", "7", "8", "7"), "2"), (("5", "5"), "0"), (("1", "2", "3"), "-1"), (("1",), "-1")], anexo=ITEM)

NO = ("arvore.h", """#ifndef ARVORE_H
#define ARVORE_H
struct s_no {
    int valor;
    struct s_no *esquerda;
    struct s_no *direita;
};
#endif
""")
ARVORE = """
    struct s_no a={-2,NULL,NULL}, b={9,NULL,NULL}, c={3,NULL,&b}, raiz={5,&a,&c};
    int forma=atoi(argv[1]);
    struct s_no *p=forma==0 ? NULL : forma==1 ? &a : forma==2 ? &c : &raiz;
"""
funcao("contar_folhas",
    "Conte os nós sem filhos em uma árvore definida em arvore.h. Devolva zero para uma árvore vazia.",
    "Count nodes with no children in the tree defined in arvore.h. Return zero for an empty tree.",
    "unsigned int contar_folhas(const struct s_no *raiz)",
    ARVORE + 'printf("%u",contar_folhas(p));',
    [(("0",), "0"), (("1",), "1"), (("2",), "1"), (("3",), "2")], anexo=NO)
funcao("somar_arvore",
    "Devolva a soma dos valores dos nós da árvore definida em arvore.h. Devolva zero para uma árvore vazia. A soma cabe em int.",
    "Return the sum of node values in the tree defined in arvore.h. Return zero for an empty tree. The sum fits an int.",
    "int somar_arvore(const struct s_no *raiz)",
    ARVORE + 'printf("%d",somar_arvore(p));',
    [(("0",), "0"), (("1",), "-2"), (("2",), "12"), (("3",), "15")], anexo=NO)


# A ordem dos temas organiza os conteúdos deste projeto.
_TEMAS = (
    ("Primeiras saídas", "First outputs", (
        "beacon_line", "three_line_bars", "draw_meter", "draw_bridge",
        "mark_spacing", "draw_stairs", "lamp_cycle", "print_tally",
    )),
    ("Texto no próprio vetor", "Editing text in place", (
        "strip_hyphens", "mask_digits", "largest_block", "count_words",
        "count_case_switches", "compress_neighbors",
    )),
    ("Programas com argumentos", "Programs with arguments", (
        "arg_initials", "arg_separators", "read_even_positions", "split_commas",
        "sign_ranges", "interleave_strings",
    )),
    ("Dígitos e frações", "Digits and fractions", ("last_digit", "sum_digits", "reduce_fraction")),
    ("Valores por endereço", "Values through pointers", ("clamp_value", "rotate_three")),
    ("Janelas e rotações", "Windows and rotations", ("shift_array_left", "max_window_sum")),
    ("Busca e junção de textos", "Text search and joining", ("common_prefix", "index_after", "join_within_capacity")),
    ("Contagem e recursão", "Counting and recursion", ("sum_up_to_limit", "stair_paths")),
    ("Leitura de bits", "Reading bits", ("common_bits", "swap_equal_nibbles")),
    ("Leitura de fluxos", "Reading streams", ("count_stdin_lines", "normalize_stdin_tabs")),
    ("Criação de vetores", "Allocating arrays", ("reverse_copy", "even_range")),
    ("Tipos e interfaces C", "C types and interfaces", (
        "point_quadrant", "move_point", "sensor_band.h", "even_report", "sign_panel",
    )),
    ("Callbacks", "Callbacks", ("count_with_filter", "combine_values")),
    ("Nós e árvores", "Nodes and trees", (
        "list_count_even", "list_last_occurrence", "list_sum_until", "count_leaves", "sum_tree",
    )),
)

_EXTRAS = {
    "C00": ("wave_line", "print_double_band", "print_gate", "countdown_marks"),
    "C01": ("swap_extremes",),
    "C02": ("short_label", "between_uppercase", "two_borders", "repeat_marks", "count_matching_signs"),
    "C05": ("second_distinct",),
    "C06": ("balance_parentheses",),
    "C10": ("copy_without_digits",),
}

TEMAS_AUTORAIS = tuple(
    (pt, en, (*nomes, *NOVOS_POR_TEMA[f"C{i:02d}"]))
    for i, (pt, en, nomes) in enumerate(_TEMAS)
)
EXTRAS_POR_TEMA = {
    codigo: (*_EXTRAS.get(codigo, ()), *EXTRAS_NOVOS[codigo])
    for codigo in (f"C{i:02d}" for i in range(len(TEMAS_AUTORAIS)))
    if codigo in _EXTRAS or codigo in EXTRAS_NOVOS
}
