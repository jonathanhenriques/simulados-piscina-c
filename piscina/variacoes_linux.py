"""Variações autorais das listas C00 a C06, sem os dois exercícios finais de cada uma."""
from itertools import combinations

from .banco import funcao, programa


VARIACOES = {}
GRUPOS = {}


def iniciar_lista(codigo):
    nomes = []
    GRUPOS[codigo] = nomes
    return nomes


def adicionar_funcao(lista, nome, texto, assinatura, driver, casos, *, permitidas=()):
    funcao(nome, texto, "", assinatura, driver, casos, permitidas=permitidas, banco=VARIACOES)
    lista.append(nome)


def adicionar_programa(lista, nome, texto, casos):
    programa(nome, texto, "", casos, banco=VARIACOES)
    lista.append(nome)


c00 = iniciar_lista("C00")
adicionar_funcao(c00, "letra_entre_colchetes",
    "Escreva o caractere recebido entre colchetes. Exemplo: com 'x', escreva [x]. Não acrescente quebra de linha.",
    "void letra_entre_colchetes(char letra)", "letra_entre_colchetes(argv[1][0]);",
    [(("x",), "[x]"), (("9",), "[9]"), ((" ",), "[ ]")], permitidas=("write",))
adicionar_funcao(c00, "alfabeto_de_dois_em_dois",
    "Escreva as letras minúsculas de a até z, pulando uma letra a cada passo. Comece em a. A saída começa com ace e não tem quebra de linha.",
    "void alfabeto_de_dois_em_dois(void)", "alfabeto_de_dois_em_dois();",
    [((), "acegikmoqsuwy")], permitidas=("write",))
adicionar_funcao(c00, "alfabeto_reverso_maiusculo",
    "Escreva as letras maiúsculas de Z até A, em ordem decrescente. Não coloque espaços ou quebra de linha.",
    "void alfabeto_reverso_maiusculo(void)", "alfabeto_reverso_maiusculo();",
    [((), "ZYXWVUTSRQPONMLKJIHGFEDCBA")], permitidas=("write",))
adicionar_funcao(c00, "mostrar_digitos_pares",
    "Mostre os dígitos pares em ordem crescente, começando por zero. Não coloque separadores nem quebra de linha.",
    "void mostrar_digitos_pares(void)", "mostrar_digitos_pares();",
    [((), "02468")], permitidas=("write",))
adicionar_funcao(c00, "marcar_sinal",
    "Mostre o caractere '-' para um número negativo, '0' para zero, ou '+' para um número positivo. Não acrescente quebra de linha.",
    "void marcar_sinal(int n)", "marcar_sinal(atoi(argv[1]));",
    [(("-8",), "-"), (("0",), "0"), (("19",), "+")], permitidas=("write",))
adicionar_funcao(c00, "pares_de_digitos",
    "Escreva todos os pares de dígitos em que o primeiro é menor que o segundo. Comece em 01 e termine em 89, ordenando pelo primeiro dígito e depois pelo segundo. Separe os pares com vírgula e espaço. Não coloque separador após o último par nem acrescente quebra de linha.",
    "void pares_de_digitos(void)", "pares_de_digitos();",
    [((), ", ".join(a + b for a, b in combinations("0123456789", 2)))], permitidas=("write",))
adicionar_funcao(c00, "duplas_de_pares",
    "Escreva todas as duplas crescentes de números pares entre 00 e 08. Use dois dígitos por número, um espaço dentro de cada dupla e uma vírgula seguida de espaço entre as duplas. Comece com 00 02 e termine com 06 08. Não acrescente quebra de linha.",
    "void duplas_de_pares(void)", "duplas_de_pares();",
    [((), ", ".join(f"{a:02} {b:02}" for a, b in combinations(range(0, 9, 2), 2)))],
    permitidas=("write",))

c01 = iniciar_lista("C01")
adicionar_funcao(c01, "definir_dez",
    "Use o endereço recebido para mudar o inteiro apontado para 10.",
    "void definir_dez(int *valor)", 'int n = atoi(argv[1]); definir_dez(&n); printf("%d", n);',
    [(("3",), "10"), (("-8",), "10")])
adicionar_funcao(c01, "definir_cem_profundo",
    "Receba um ponteiro para um ponteiro de inteiro. Mude o inteiro no fim dessa cadeia de endereços para 100. Os dois ponteiros são válidos.",
    "void definir_cem_profundo(int **endereco)",
    'int n = atoi(argv[1]); int *p = &n; definir_cem_profundo(&p); printf("%d", n);',
    [(("0",), "100"), (("-4",), "100")])
adicionar_funcao(c01, "ordenar_dois",
    "Deixe o menor dos dois valores no endereço primeiro e o maior no endereço segundo. Se forem iguais, mantenha os dois como estão.",
    "void ordenar_dois(int *primeiro, int *segundo)",
    'int a = atoi(argv[1]), b = atoi(argv[2]); ordenar_dois(&a, &b); printf("%d %d", a, b);',
    [(("7", "2"), "2 7"), (("-1", "6"), "-1 6"), (("4", "4"), "4 4")])
adicionar_funcao(c01, "dividir_por_dez",
    "Receba um inteiro positivo ou zero. Grave o quociente da divisão por 10 em dezenas e o resto em unidades.",
    "void dividir_por_dez(int n, int *dezenas, int *unidades)",
    'int q = -1, r = -1; dividir_por_dez(atoi(argv[1]), &q, &r); printf("%d %d", q, r);',
    [(("35",), "3 5"), (("7",), "0 7"), (("0",), "0 0")])
adicionar_funcao(c01, "dividir_no_proprio_par",
    "O primeiro endereço guarda um inteiro positivo ou zero, e o segundo guarda um divisor positivo. Substitua o primeiro valor pelo quociente e o segundo pelo resto, usando os valores originais.",
    "void dividir_no_proprio_par(int *valor, int *divisor)",
    'int a = atoi(argv[1]), b = atoi(argv[2]); dividir_no_proprio_par(&a, &b); printf("%d %d", a, b);',
    [(("19", "4"), "4 3"), (("0", "3"), "0 0"), (("7", "8"), "0 7")])
adicionar_funcao(c01, "mostrar_texto_entre_barras",
    "Mostre uma barra vertical, o texto recebido e outra barra vertical. Uma string vazia produz duas barras. Não acrescente quebra de linha.",
    "void mostrar_texto_entre_barras(const char *texto)", "mostrar_texto_entre_barras(argv[1]);",
    [(("lua",), "|lua|"), (("",), "||"), (("a b",), "|a b|")], permitidas=("write",))
adicionar_funcao(c01, "contar_sem_espacos",
    "Retorne o número de caracteres da string que não são espaços comuns (' '). Não conte o terminador '\\0'.",
    "unsigned int contar_sem_espacos(const char *texto)", 'printf("%u", contar_sem_espacos(argv[1]));',
    [(("a b c ",), "3"), (("   ",), "0"), (("",), "0")])

c02 = iniciar_lista("C02")
adicionar_funcao(c02, "copiar_em_maiusculas",
    "Copie a string origem para destino e transforme as letras de a a z em maiúsculas durante a cópia. Termine destino com '\\0' e retorne seu endereço. O destino tem espaço suficiente.",
    "char *copiar_em_maiusculas(char *destino, const char *origem)",
    'char d[64]; char *r = copiar_em_maiusculas(d, argv[1]); printf("%s", r == d ? d : "ponteiro incorreto");',
    [(("aZ-9",), "AZ-9"), (("",), ""), (("dia claro",), "DIA CLARO")])
adicionar_funcao(c02, "copiar_e_completar",
    "Copie até largura caracteres da origem para destino. Se a origem acabar antes, complete as posições restantes com pontos. Escreva '\\0' na posição largura. O destino tem espaço para largura mais um caractere.",
    "void copiar_e_completar(char *destino, const char *origem, unsigned int largura)",
    'char d[64]; copiar_e_completar(d, argv[1], (unsigned)atoi(argv[2])); printf("%s", d);',
    [(("lua", "5"), "lua.."), (("sol", "2"), "so"), (("", "3"), "..."), (("x", "0"), "")])
adicionar_funcao(c02, "so_letras_ou_traco",
    "Retorne 1 se o texto for composto apenas por letras de A a Z, de a a z ou pelo caractere '-'. Retorne 0 se houver outro caractere ou se o texto estiver vazio.",
    "int so_letras_ou_traco(const char *texto)", 'printf("%d", so_letras_ou_traco(argv[1]));',
    [(("Sol-Lua",), "1"), (("a3",), "0"), (("",), "0"), (("-",), "1")])
adicionar_funcao(c02, "so_digitos_pares",
    "Retorne 1 se o texto contiver apenas os dígitos 0, 2, 4, 6 e 8. A string vazia conta como válida. Retorne 0 ao encontrar qualquer outro caractere.",
    "int so_digitos_pares(const char *texto)", 'printf("%d", so_digitos_pares(argv[1]));',
    [(("028",), "1"), (("203",), "0"), ((" 2",), "0"), (("",), "1")])
adicionar_funcao(c02, "minusculas_ou_espacos",
    "Retorne 1 quando todos os caracteres forem letras de a a z ou espaços comuns. A string vazia é válida. Retorne 0 para qualquer outro caractere.",
    "int minusculas_ou_espacos(const char *texto)", 'printf("%d", minusculas_ou_espacos(argv[1]));',
    [(("dia claro",), "1"), (("Dia",), "0"), (("dia9",), "0"), (("",), "1")])
adicionar_funcao(c02, "maiusculas_ou_digitos",
    "Retorne 1 se houver pelo menos um caractere e todos forem letras de A a Z ou dígitos de 0 a 9. Nos demais casos, retorne 0.",
    "int maiusculas_ou_digitos(const char *texto)", 'printf("%d", maiusculas_ou_digitos(argv[1]));',
    [(("AB12",), "1"), (("A-b",), "0"), (("",), "0"), (("99",), "1")])
adicionar_funcao(c02, "contar_imprimiveis",
    "Conte os caracteres que ocupam as posições de 32 a 126 da tabela ASCII, incluindo o espaço comum. Não conte tabulação, quebra de linha nem o terminador '\\0'.",
    "unsigned int contar_imprimiveis(const char *texto)", 'printf("%u", contar_imprimiveis(argv[1]));',
    [(("a\tb\n c",), "4"), (("\t\n",), "0"), ((" !~",), "3"), (("",), "0")])
adicionar_funcao(c02, "maiusculas_ate_ponto",
    "Na própria string, transforme as minúsculas antes do primeiro ponto em maiúsculas. Preserve o ponto e o restante do texto. Se não houver ponto, percorra a string inteira.",
    "void maiusculas_ate_ponto(char *texto)", 'maiusculas_ate_ponto(argv[1]); printf("%s", argv[1]);',
    [(("lua.txt",), "LUA.txt"), (("abCD",), "ABCD"), ((".sol",), ".sol"), (("",), "")])
adicionar_funcao(c02, "minusculas_apos_traco",
    "Na própria string, transforme em minúsculas as letras de A a Z depois do primeiro hífen. Preserve o trecho anterior e o hífen. Se não houver hífen, o texto fica como está.",
    "void minusculas_apos_traco(char *texto)", 'minusculas_apos_traco(argv[1]); printf("%s", argv[1]);',
    [(("AA-BB-C",), "AA-bb-c"), (("SOL",), "SOL"), (("-LUA",), "-lua")])
adicionar_funcao(c02, "titular_por_hifen",
    "Trate cada trecho entre hífens como uma palavra. Deixe a primeira letra do trecho em maiúscula quando ela ocupar a primeira posição. Deixe as demais letras em minúscula. Preserve os hífens e outros caracteres.",
    "void titular_por_hifen(char *texto)", 'titular_por_hifen(argv[1]); printf("%s", argv[1]);',
    [(("dia-CLARO--lua",), "Dia-Claro--Lua"), (("9DIA-a",), "9dia-A"), (("",), "")])
adicionar_funcao(c02, "copiar_com_marcador",
    "Copie origem para destino respeitando capacidade, que inclui o '\\0'. Se capacidade for zero, não escreva. Se o texto for truncado e houver espaço para um caractere, substitua o último caractere copiado por '~'. Retorne o comprimento original da origem.",
    "unsigned int copiar_com_marcador(char *destino, const char *origem, unsigned int capacidade)",
    'char d[64] = "X"; unsigned r = copiar_com_marcador(d, argv[1], (unsigned)atoi(argv[2])); printf("%u|%s", r, d);',
    [(("janela", "4"), "6|ja~"), (("oi", "4"), "2|oi"), (("oi", "0"), "2|X"), (("oi", "1"), "2|")])

c03 = iniciar_lista("C03")
adicionar_funcao(c03, "comparar_sem_caixa",
    "Compare duas strings ignorando a diferença entre maiúsculas e minúsculas nas letras de A a Z. Retorne -1 se a primeira vier antes, 0 se forem iguais ou 1 se a primeira vier depois. Compare os demais caracteres pelo seu valor.",
    "int comparar_sem_caixa(const char *a, const char *b)", 'printf("%d", comparar_sem_caixa(argv[1], argv[2]));',
    [(("Lua", "lUA"), "0"), (("ab", "ABC"), "-1"), (("zed", "A"), "1"), (("", ""), "0")])
adicionar_funcao(c03, "comparar_ate_delimitador",
    "Compare os trechos iniciais de a e b até o primeiro caractere delimitador de cada string ou até seu fim. Retorne -1, 0 ou 1 conforme o primeiro trecho seja menor, igual ou maior que o segundo.",
    "int comparar_ate_delimitador(const char *a, const char *b, char delimitador)",
    'printf("%d", comparar_ate_delimitador(argv[1], argv[2], argv[3][0]));',
    [(("sol.aa", "sol.bb", "."), "0"), (("a;x", "ab;", ";"), "-1"), (("xy", "x,z", ","), "1")])
adicionar_funcao(c03, "juntar_com_hifen",
    "Acrescente origem ao fim de destino. Insira um hífen entre os dois textos apenas quando ambos tiverem conteúdo. A área de destino tem espaço suficiente.",
    "void juntar_com_hifen(char *destino, const char *origem)",
    'char d[64]; strcpy(d, argv[1]); juntar_com_hifen(d, argv[2]); printf("%s", d);',
    [(("sol", "lua"), "sol-lua"), (("", "lua"), "lua"), (("sol", ""), "sol"), (("", ""), "")])
adicionar_funcao(c03, "juntar_so_digitos",
    "Ao fim de destino, acrescente até limite dígitos encontrados em origem, mantendo a ordem. Ignore letras e outros caracteres. Termine destino com '\\0'. A área de destino tem espaço suficiente.",
    "void juntar_so_digitos(char *destino, const char *origem, unsigned int limite)",
    'char d[64]; strcpy(d, argv[1]); juntar_so_digitos(d, argv[2], (unsigned)atoi(argv[3])); printf("%s", d);',
    [(("ref", "a1b2c3", "2"), "ref12"), (("", "ab5", "9"), "5"), (("X", "123", "0"), "X")])

c04 = iniciar_lista("C04")
adicionar_funcao(c04, "comprimento_ate_espaco",
    "Retorne o número de caracteres antes do primeiro espaço comum. Se não houver espaço, retorne o comprimento do texto. Se o texto começar com espaço, retorne zero.",
    "unsigned int comprimento_ate_espaco(const char *texto)", 'printf("%u", comprimento_ate_espaco(argv[1]));',
    [(("dia claro",), "3"), (("sol",), "3"), ((" lua",), "0"), (("",), "0")])
adicionar_funcao(c04, "mostrar_prefixo_limitado",
    "Mostre no máximo limite caracteres do início da string. Se o texto for mais curto, pare em '\\0'. Não acrescente quebra de linha.",
    "void mostrar_prefixo_limitado(const char *texto, unsigned int limite)",
    "mostrar_prefixo_limitado(argv[1], (unsigned)atoi(argv[2]));",
    [(("ceu", "2"), "ce"), (("sol", "8"), "sol"), (("lua", "0"), "")], permitidas=("write",))
adicionar_funcao(c04, "mostrar_inteiro_com_sinal",
    "Mostre um inteiro em decimal. Escreva '+' antes de todo valor positivo ou zero, e '-' antes dos negativos. O argumento cabe em int. Considere também o menor valor do tipo. Não acrescente quebra de linha.",
    "void mostrar_inteiro_com_sinal(int valor)", "mostrar_inteiro_com_sinal(atoi(argv[1]));",
    [(("0",), "+0"), (("-321",), "-321"), (("8",), "+8"), (("-2147483648",), "-2147483648")],
    permitidas=("write",))
adicionar_funcao(c04, "ler_decimal_um_sinal",
    "Ignore espaços e tabulações no começo do texto. Leia no máximo um sinal opcional, '+' ou '-', seguido dos dígitos em decimal. Pare no primeiro caractere que não for dígito. Retorne zero se não houver dígitos. Os resultados dos testes cabem em int.",
    "int ler_decimal_um_sinal(const char *texto)", 'printf("%d", ler_decimal_um_sinal(argv[1]));',
    [((" \t-17g",), "-17"), (("+08",), "8"), (("--2",), "0"), (("xyz",), "0"), (("",), "0")])

c05 = iniciar_lista("C05")
adicionar_funcao(c05, "produto_dos_impares",
    "Calcule, com um laço, o produto dos números ímpares positivos até n, inclusive. Para n igual a zero, retorne 1. Para n negativo, retorne 0. Nos testes, n é no máximo 12.",
    "int produto_dos_impares(int n)", 'printf("%d", produto_dos_impares(atoi(argv[1])));',
    [(("7",), "105"), (("8",), "105"), (("0",), "1"), (("-3",), "0")])
adicionar_funcao(c05, "produto_dos_pares_recursivo",
    "Calcule, com recursão, o produto dos números pares positivos até n, inclusive. Retorne 1 se n for 0 ou 1, e 0 se for negativo. Nos testes, n é no máximo 12.",
    "int produto_dos_pares_recursivo(int n)", 'printf("%d", produto_dos_pares_recursivo(atoi(argv[1])));',
    [(("6",), "48"), (("7",), "48"), (("1",), "1"), (("-2",), "0")])
adicionar_funcao(c05, "potencia_iterativa_mais_um",
    "Calcule base elevada ao expoente e some 1 ao resultado. Use um laço. Retorne 0 para expoente negativo. Para expoente 0, retorne 2, inclusive se a base for zero. Os resultados cabem em int.",
    "int potencia_iterativa_mais_um(int base, int expoente)",
    'printf("%d", potencia_iterativa_mais_um(atoi(argv[1]), atoi(argv[2])));',
    [(("2", "3"), "9"), (("-2", "3"), "-7"), (("0", "0"), "2"), (("3", "-1"), "0")])
adicionar_funcao(c05, "potencia_recursiva_de_tres",
    "Use recursão para calcular 3 elevado a expoente. Se expoente for zero, retorne 1. Se for negativo, retorne 0. O maior expoente dos testes é 12.",
    "int potencia_recursiva_de_tres(int expoente)",
    'printf("%d", potencia_recursiva_de_tres(atoi(argv[1])));',
    [(("4",), "81"), (("1",), "3"), (("0",), "1"), (("-4",), "0")])
adicionar_funcao(c05, "sequencia_dois_e_tres",
    "Os termos de índice 0 e 1 valem 2 e 3. A partir do índice 2, cada termo é a soma dos dois anteriores. Retorne o termo do índice pedido, ou -1 para índice negativo. O maior índice é 20.",
    "int sequencia_dois_e_tres(int indice)", 'printf("%d", sequencia_dois_e_tres(atoi(argv[1])));',
    [(("0",), "2"), (("1",), "3"), (("5",), "21"), (("-1",), "-1")])
adicionar_funcao(c05, "raiz_inteira_inferior",
    "Retorne o maior inteiro não negativo cujo quadrado seja menor ou igual a n. Para n negativo, retorne -1. Os testes incluem valores próximos do máximo de int.",
    "int raiz_inteira_inferior(int n)", 'printf("%d", raiz_inteira_inferior(atoi(argv[1])));',
    [(("27",), "5"), (("25",), "5"), (("0",), "0"), (("-1",), "-1"), (("2147483647",), "46340")])
adicionar_funcao(c05, "eh_composto",
    "Retorne 1 se n for composto, isto é, se for maior que 1 e tiver algum divisor positivo entre 2 e n menos 1. Retorne 0 para números primos, 1, zero e negativos.",
    "int eh_composto(int n)", 'printf("%d", eh_composto(atoi(argv[1])));',
    [(("9",), "1"), (("13",), "0"), (("2",), "0"), (("1",), "0"), (("-4",), "0")])

c06 = iniciar_lista("C06")
adicionar_programa(c06, "identificar_programa",
    "Mostre 'Programa ' seguido do nome com que o executável foi chamado e de uma quebra de linha. Se o nome contiver um caminho, use só o trecho depois da última barra.",
    [((), "Programa ft_identificar_programa\n"), (("ignorar",), "Programa ft_identificar_programa\n")])
adicionar_programa(c06, "argumentos_com_marcador",
    "Mostre cada argumento em uma linha, na ordem recebida. Escreva '> ' antes do texto da linha. Um argumento vazio ainda produz o marcador e a quebra de linha. Sem argumentos, a saída fica vazia.",
    [(("sol", "lua"), "> sol\n> lua\n"), (("", "a b"), "> \n> a b\n"), ((), "")])
