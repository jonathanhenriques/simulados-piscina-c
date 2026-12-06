"""Desafios de autoria do Mergulho C, organizados por habilidade."""
from collections import defaultdict

from .banco import ITEM, Exercicio, caso, funcao, programa


DESAFIOS_NOVOS = {}
NOVOS_POR_TEMA = defaultdict(list)
EXTRAS_NOVOS = defaultdict(list)
DIFICULDADES_NOVAS = {}


def _registrar(tema, nivel, nome, extra):
    grupos = EXTRAS_NOVOS if extra else NOVOS_POR_TEMA
    grupos[f"C{tema:02d}"].append(nome)
    DIFICULDADES_NOVAS[nome] = nivel


def desafio(tema, nivel, nome, pt, en, prototipo, driver, exemplos, *, extra=False, **opcoes):
    funcao(nome, pt, en, prototipo, driver, exemplos, banco=DESAFIOS_NOVOS, **opcoes)
    _registrar(tema, nivel, nome, extra)


def executavel(tema, nivel, nome, pt, en, exemplos, *, extra=False, **opcoes):
    programa(nome, pt, en, exemplos, banco=DESAFIOS_NOVOS, **opcoes)
    _registrar(tema, nivel, nome, extra)


def inteiro(tema, nivel, nome, pt, en, parametros, exemplos, *, extra=False):
    assinatura = ", ".join(f"int {p}" for p in parametros.split())
    valores = ", ".join(f"atoi(argv[{i}])" for i, _ in enumerate(parametros.split(), 1))
    desafio(tema, nivel, nome, pt, en, f"int {nome}({assinatura})",
            f'printf("%d", {nome}({valores}));', exemplos, extra=extra)


def desenho(tema, nivel, nome, pt, en, parametros, exemplos, *, extra=False):
    assinatura = ", ".join(f"unsigned int {p}" for p in parametros.split())
    valores = ", ".join(f"(unsigned int)atoi(argv[{i}])" for i, _ in enumerate(parametros.split(), 1))
    desafio(tema, nivel, nome, pt, en, f"void {nome}({assinatura})",
            f"{nome}({valores});", exemplos, extra=extra, permitidas=("write",))


# Saída
desenho(0, "easy", "print_locker_labels",
    "Na mesma linha, escreva os armários de 1 a n no formato L1 L2 L3. Use um espaço entre rótulos e termine com quebra de linha. n vai de 0 a 9.",
    "Print locker labels from 1 to n on one line in the form L1 L2 L3. Put one space between labels and end with a newline. n is between 0 and 9.",
    "n", [(("3",), "L1 L2 L3\n"), (("0",), "\n"), (("1",), "L1\n"), (("9",), "L1 L2 L3 L4 L5 L6 L7 L8 L9\n")])
desenho(0, "easy", "print_signal_panel",
    "Escreva disponiveis sinais +, uma barra vertical e ocupados pontos, nessa ordem. Os parâmetros indicam quantas vezes cada símbolo aparece. Termine com uma quebra de linha.",
    "Print disponiveis plus signs, one vertical bar, and ocupados dots, in that order. The parameters give the number of times each symbol appears. End with a newline.",
    "disponiveis ocupados", [(("3", "2"), "+++|..\n"), (("0", "2"), "|..\n"), (("1", "0"), "+|\n"), (("0", "0"), "|\n")])
desenho(0, "medium", "draw_hollow_corner",
    "Escreva n linhas de largura crescente, começando em 1. Cada linha começa com +. Complete com pontos, exceto na última linha, que só tem +. Termine cada linha com quebra. Para zero, a saída fica vazia.",
    "Print n rows with increasing widths starting at 1. Each row starts with +. Fill with dots, except on the final row, which is all +. End every row with a newline. For zero, print nothing.",
    "n", [(("4",), "+\n+.\n+..\n++++\n"), (("1",), "+\n"), (("0",), "")])
desenho(0, "easy", "seat_map_row",
    "Desenhe n assentos com pontos. Se bloqueado for um índice válido, contado a partir de zero, escreva # nessa posição. Termine com uma quebra de linha.",
    "Draw n seats as dots. If blocked is a valid zero-based index, print # at that position. End with a newline.",
    "n bloqueado", [(("5", "1"), ".#...\n"), (("3", "0"), "#..\n"), (("3", "3"), "...\n"), (("0", "0"), "\n")],
    extra=True)
desenho(0, "easy", "draw_waypoints",
    "Escreva n pares de sinais em uma só linha. O primeiro par é <> e cada par seguinte alterna entre >< e <>. Separe pares por espaço e termine com uma quebra.",
    "Print n pairs of signs on one line. Start with <> and alternate between >< and <>. Separate pairs with spaces and end with a newline.",
    "n", [(("3",), "<> >< <>\n"), (("2",), "<> ><\n"), (("0",), "\n"), (("1",), "<>\n")],
    extra=True)

# Texto no próprio vetor
desafio(1, "easy", "trim_tag_edges",
    "Remova os caracteres # do começo e do fim do texto, no próprio vetor. Preserve todos os caracteres entre o primeiro e o último que não sejam #. Termine a cadeia com o byte nulo.",
    "Remove # characters from both ends of the text in place. Preserve everything between the first and last non-# bytes. Null-terminate the string.",
    "void trim_tag_edges(char *texto)", 'trim_tag_edges(argv[1]); printf("%s", argv[1]);',
    [(("##ar#co#",), "ar#co"), (("###",), ""), (("porto",), "porto"), (("",), ""), (("a#",), "a")])
desafio(1, "medium", "mask_bracket_digits",
    "No próprio vetor, troque por * apenas os dígitos que aparecem entre colchetes. Os colchetes não se aninham. Uma abertura sem fechamento vale até o fim da cadeia.",
    "In place, replace only digits inside square brackets with *. Brackets do not nest. An unclosed opening bracket applies to the end of the string.",
    "void mask_bracket_digits(char *texto)", 'mask_bracket_digits(argv[1]); printf("%s", argv[1]);',
    [(("p1[4z9]0",), "p1[*z*]0"), (("[22]3[5",), "[**]3[*"), (("7",), "7"), (("",), "")])
desafio(1, "easy", "capitalize_route",
    "Converta para maiúscula cada letra ASCII minúscula que esteja no primeiro byte do texto ou imediatamente após /. Preserve os demais bytes. Faça a alteração no mesmo vetor.",
    "Uppercase every lowercase ASCII letter at the very start of the string or immediately after /. Preserve all other bytes. Edit the existing array.",
    "void capitalize_route(char *rota)", 'capitalize_route(argv[1]); printf("%s", argv[1]);',
    [(("rio/serra/oeste",), "Rio/Serra/Oeste"), (("/a//b/7c/",), "/A//B/7c/"), (("A-b/ x",), "A-b/ x"), (("",), "")])
desafio(1, "hard", "group_digits_first",
    "Reorganize o texto no mesmo vetor com os dígitos ASCII primeiro e os demais bytes depois. Preserve a ordem relativa dentro de cada grupo e o terminador nulo.",
    "Rearrange the text in place with ASCII digits first and all other bytes after them. Preserve relative order within each group and keep the null terminator.",
    "void group_digits_first(char *texto)", 'group_digits_first(argv[1]); printf("%s", argv[1]);',
    [(("p4q0-2b",), "402pq-b"), (("8a9 b",), "89a b"), (("abc",), "abc"), (("012",), "012"), (("",), "")],
    extra=True)
desafio(1, "medium", "cut_single_hash",
    "Encurte a string no primeiro # isolado. Cada par ## consecutivo é preservado e ignorado pela busca. Em ###, preserve os dois primeiros e corte no terceiro.",
    "Cut the string at the first unpaired #. Preserve and skip each ## pair. In ###, keep the first two and cut at the third.",
    "void cut_single_hash(char *texto)", 'cut_single_hash(argv[1]); printf("%s", argv[1]);',
    [(("rio##azul#fim",), "rio##azul"), (("###eco",), "##"), (("#corte",), ""), (("r##",), "r##"), (("",), "")])

# Argumentos
executavel(2, "easy", "spot_marker",
    "Receba um texto. Procure @ somente antes do primeiro sinal de dois-pontos. Escreva sinal se encontrar, ou limpo se não encontrar. Com outra quantidade de argumentos, escreva uso. Termine sempre com quebra de linha.",
    "Take one string. Look for @ only before the first colon. Print sinal if found or limpo otherwise. For any other argument count, print uso. Always end with a newline.",
    [(("van@17:reserva",), "sinal\n"), (("van17:@reserva",), "limpo\n"), (("",), "limpo\n"),
     (("@",), "sinal\n"), ((), "uso\n"), (("um", "dois"), "uso\n")])
executavel(2, "medium", "wrap_nonempty_args",
    "Imprima os argumentos não vazios entre chaves, na ordem de chegada. Separe um bloco do outro com |. Mesmo sem blocos, termine com uma quebra de linha.",
    "Print non-empty arguments in braces in input order. Put | between blocks. End with a newline even if there are no blocks.",
    [(("sul", "", "rio"), "{sul}|{rio}\n"), (("", ""), "\n"), (("com espaco",), "{com espaco}\n"), ((), "\n")])
executavel(2, "medium", "longest_label",
    "Escreva o argumento com mais bytes. Em empate, use o último dos empatados. Escreva apenas a quebra se não houver argumentos ou se todos forem vazios.",
    "Print the argument with the most bytes. On ties, pick the last tied argument. Print only a newline for no arguments or all empty arguments.",
    [(("rio", "sul", "cai"), "cai\n"), (("u", "folha", "sol"), "folha\n"), ((), "\n"), (("", ""), "\n"), (("a", "z"), "z\n")])
executavel(2, "easy", "reverse_arg_endings",
    "Leia os argumentos do último para o primeiro. De cada argumento não vazio, escreva apenas seu último byte. Depois, escreva a quebra de linha. Os argumentos são ASCII.",
    "Read arguments from last to first. Print only the last byte of each non-empty argument. Then print a newline. Arguments are ASCII.",
    [(("sol", "", "mar", "7"), "7rl\n"), (("u", "v"), "vu\n"), (("",), "\n"), ((), "\n")],
    extra=True)
executavel(2, "medium", "route_arg_flags",
    "Para cada argumento, escreva + se tiver exatamente uma barra / com algum byte antes e depois. Escreva - nos demais casos. Termine com uma quebra de linha.",
    "For each argument, print + if it has exactly one / with at least one byte on either side. Otherwise print -. End with a newline.",
    [(("rio/serra", "a/b/c", "/lado", "oeste/"), "+---\n"), (("x/y", "a b/c", ""), "++-\n"), ((), "\n"), (("/",), "-\n")],
    extra=True)

# Dígitos e frações
desafio(3, "medium", "ticket_minutes",
    "Valide um horário no formato HH:MM, com exatamente cinco bytes. Aceite horas de 00 a 23 e minutos de 00 a 59. Retorne os minutos desde meia-noite, ou -1 se o horário for inválido.",
    "Validate a time in the exact five-byte HH:MM format. Accept hours 00 through 23 and minutes 00 through 59. Return minutes since midnight or -1 for invalid input.",
    "int ticket_minutes(const char *texto)", 'printf("%d", ticket_minutes(argv[1]));',
    [(("07:05",), "425"), (("23:59",), "1439"), (("00:00",), "0"), (("7:05",), "-1"),
     (("24:00",), "-1"), (("1x:00",), "-1"), (("12:60",), "-1"), (("",), "-1")])
desafio(3, "medium", "read_lamp_code",
    "Decodifique uma palavra de até oito bytes de uma fileira de lâmpadas. o vale 0, x vale 1, e o primeiro byte tem o maior peso binário. Retorne -1 para entrada vazia, longa demais ou com outro byte.",
    "Decode a string of up to eight lamp states. o is 0, x is 1, and the first byte is most significant. Return -1 for empty, oversized, or otherwise invalid input.",
    "int read_lamp_code(const char *codigo)", 'printf("%d", read_lamp_code(argv[1]));',
    [(("xoxo",), "10"), (("ooo",), "0"), (("xxxxxxxx",), "255"), (("",), "-1"), (("oxX",), "-1"),
     (("ooooooooo",), "-1")], extra=True)
inteiro(3, "easy", "digit_balance_right",
    "A partir da direita, some o primeiro dígito, subtraia o segundo e siga alternando. Retorne o saldo. O número está entre 0 e 99999999.",
    "Start on the right, add the first digit, subtract the second, and continue alternating. Return the balance. The number is between 0 and 99999999.",
    "numero", [(("528",), "11"), (("81",), "-7"), (("0",), "0"), (("1010",), "-2")])
inteiro(3, "easy", "packing_boxes",
    "Retorne o menor número de caixas que comporta todas as peças, com a mesma capacidade por caixa. Para capacidade menor que 1 ou peças negativas, retorne -1.",
    "Return the smallest number of boxes for all pieces, with the same capacity in each box. Return -1 for capacity below 1 or a negative piece count.",
    "pecas capacidade", [(("13", "4"), "4"), (("12", "4"), "3"), (("0", "3"), "0"), (("9", "0"), "-1"),
                         (("2147483647", "2"), "1073741824")])
desafio(3, "medium", "read_badge_suffix",
    "Retorne o número formado pelos dígitos consecutivos no fim do texto. Se o último byte não for um dígito, retorne -1. Esse sufixo tem no máximo seis dígitos.",
    "Return the number formed by consecutive trailing digits. If the last byte is not a digit, return -1. The suffix contains at most six digits.",
    "int read_badge_suffix(const char *texto)", 'printf("%d", read_badge_suffix(argv[1]));',
    [(("box7-0042",), "42"), (("kit000",), "0"), (("91",), "91"), (("u2a",), "-1"), (("",), "-1")])

# Valores por endereço
desafio(4, "easy", "assign_to_boxes",
    "Divida *pecas igualmente entre caixas, guardando as sobras em *pecas e a quantidade por caixa em *por_caixa. Os endereços são distintos e as quantidades são não negativas. Com zero caixas, preserve as peças e grave zero em *por_caixa.",
    "Split *pieces equally into boxes, leaving the remainder in *pieces and writing the amount per box to *each. The addresses are distinct and the amounts non-negative. For zero boxes, keep the pieces and write zero to *each.",
    "void assign_to_boxes(int *pecas, int caixas, int *por_caixa)",
    """
    int pecas = atoi(argv[1]), cada = -1;
    assign_to_boxes(&pecas, atoi(argv[2]), &cada);
    printf("%d sobra, %d por caixa", pecas, cada);
    """,
    [(("17", "5"), "2 sobra, 3 por caixa"), (("3", "7"), "3 sobra, 0 por caixa"),
     (("12", "3"), "0 sobra, 4 por caixa"), (("8", "0"), "8 sobra, 0 por caixa")])
desafio(4, "easy", "order_two_bounds",
    "Os dois ponteiros apontam para limites de um intervalo. Troque os valores se o primeiro for maior, e devolva 1 nesse caso. Devolva 0 se já estiverem em ordem, inclusive se forem iguais ou se os endereços coincidirem.",
    "The two pointers hold interval bounds. Swap the values if the first is larger and return 1 in that case. Return 0 if they are already ordered, including equal values or identical addresses.",
    "int order_two_bounds(int *inicio, int *fim)",
    """
    int a = atoi(argv[1]), b = atoi(argv[2]);
    int *fim = &b;
    if (argc > 3) fim = &a;
    int trocou = order_two_bounds(&a, fim);
    printf("%d:%d,%d", trocou, a, *fim);
    """,
    [(("20", "-2"), "1:-2,20"), (("-2", "20"), "0:-2,20"), (("5", "5"), "0:5,5"),
     (("9", "0", "mesmo endereco"), "0:9,9")])
desafio(4, "easy", "record_bounds",
    "Guarde o menor de três valores em *baixo e o maior em *alto. Os dois endereços são válidos e distintos.",
    "Write the smallest of three values to *low and the largest to *high. The two addresses are valid and distinct.",
    "void record_bounds(int a, int b, int c, int *baixo, int *alto)",
    """
    int baixo = 0, alto = 0;
    record_bounds(atoi(argv[1]), atoi(argv[2]), atoi(argv[3]), &baixo, &alto);
    printf("%d,%d", baixo, alto);
    """,
    [(("3", "-7", "1"), "-7,3"), (("20", "20", "20"), "20,20"), (("6", "1", "9"), "1,9")])
desafio(4, "medium", "transfer_units",
    "Mova o máximo de unidades possível de *origem para *destino, sem exceder capacidade nem mover mais que pedido. Se o destino já estiver na capacidade ou acima dela, mova zero. Atualize os dois contadores e retorne o total movido. Valores não negativos e endereços distintos.",
    "Move as many units as possible from *source to *destination without exceeding capacity or moving more than requested. Move zero if the destination is already at or above capacity. Update both counts and return the amount moved. Inputs are non-negative and addresses distinct.",
    "int transfer_units(int *origem, int *destino, int capacidade, int pedido)",
    """
    int a = atoi(argv[1]), b = atoi(argv[2]);
    int n = transfer_units(&a, &b, atoi(argv[3]), atoi(argv[4]));
    printf("%d:%d,%d", n, a, b);
    """,
    [(("9", "2", "8", "4"), "4:5,6"), (("4", "7", "8", "9"), "1:3,8"),
     (("3", "1", "10", "8"), "3:0,4"), (("7", "9", "8", "3"), "0:7,9")])
desafio(4, "medium", "keep_nearer_zero",
    "Substitua o inteiro apontado se o novo valor estiver estritamente mais perto de zero. Retorne 1 se houve troca, ou 0 em caso de empate ou se o valor existente estiver mais perto. Aceite todo o intervalo do tipo int.",
    "Replace the referenced integer if the candidate is strictly closer to zero. Return 1 for replacement or 0 for ties or when the existing value is closer. Accept the full int range.",
    "int keep_nearer_zero(int *atual, int candidato)",
    """
    int atual = atoi(argv[1]);
    int mudou = keep_nearer_zero(&atual, atoi(argv[2]));
    printf("%d:%d", mudou, atual);
    """,
    [(("-8", "3"), "1:3"), (("5", "-5"), "0:5"), (("2", "-6"), "0:2"),
     (("-2147483648", "2147483647"), "1:2147483647")], extra=True)

# Vetores
VETOR = """
    int v[64];
    int n = argc - 1;
    for (int i = 0; i < n; ++i) v[i] = atoi(argv[i + 1]);
"""
MOSTRAR_VETOR = """
    for (int i = 0; i < n; ++i) {
        if (i) printf(",");
        printf("%d", v[i]);
    }
"""
desafio(5, "medium", "sequence_deltas",
    "A partir do segundo elemento, substitua cada leitura pela diferença entre seu valor original e a leitura anterior. Preserve o primeiro elemento. O vetor pode estar vazio e as diferenças cabem em int.",
    "From the second element onward, replace each reading with its original value minus the preceding original reading. Keep the first element. The array can be empty and differences fit int.",
    "void sequence_deltas(int *v, int n)", VETOR + "sequence_deltas(v, n);" + MOSTRAR_VETOR,
    [(("5", "8", "6", "12"), "5,3,-2,6"), (("3", "3", "3"), "3,0,0"),
     (("-2",), "-2"), ((), "")])
desafio(5, "medium", "first_steep_drop",
    "Retorne o índice, contado a partir de zero, da primeira leitura que caiu mais que limite em relação à anterior. Retorne -1 se não houver. O limite é não negativo. As leituras podem ocupar todo o intervalo de int.",
    "Return the zero-based index of the first reading that decreased by more than the limit from the previous reading. Return -1 if none does. The limit is non-negative. Readings may span the full int range.",
    "int first_steep_drop(const int *v, int n, int limite)",
    """
    int v[64];
    for (int i = 2; i < argc; ++i) v[i - 2] = atoi(argv[i]);
    printf("%d", first_steep_drop(v, argc - 2, atoi(argv[1])));
    """,
    [(("3", "8", "5", "1", "0"), "2"), (("4", "8", "5", "1", "0"), "-1"),
     (("0",), "-1"), (("0", "7"), "-1"), (("8", "2147483647", "-2147483648"), "1")])
desafio(5, "medium", "compact_zero_tail",
    "Mova todos os zeros para o fim do vetor, mantendo a ordem dos demais elementos. Faça isso no mesmo vetor e retorne quantos valores não eram zero.",
    "Move all zeros to the end of the array, keeping other elements in their original order. Do it in place and return the number of nonzero elements.",
    "int compact_zero_tail(int *v, int n)",
    VETOR + 'printf("%d:", compact_zero_tail(v, n));' + MOSTRAR_VETOR,
    [(("0", "2", "0", "-3", "9"), "3:2,-3,9,0,0"), (("0", "0"), "0:0,0"),
     (("1", "2"), "2:1,2"), ((), "0:")], extra=True)
desafio(5, "hard", "insert_sorted_reading",
    "Insira valor num vetor em ordem crescente apenas se ele ainda não aparecer e houver espaço. Desloque os elementos no próprio vetor e devolva o novo comprimento. Em caso de repetição ou vetor cheio, preserve tudo e retorne n.",
    "Insert value in an ascending array only if it is absent and capacity allows it. Shift elements in place and return the new length. For a duplicate or full array, leave it unchanged and return n.",
    "int insert_sorted_reading(int *v, int n, int capacidade, int valor)",
    """
    int v[64];
    int n = argc - 3;
    for (int i = 0; i < n; ++i) v[i] = atoi(argv[i + 3]);
    n = insert_sorted_reading(v, n, atoi(argv[1]), atoi(argv[2]));
    printf("%d:", n);
    """ + MOSTRAR_VETOR,
    [(("5", "4", "1", "3", "9"), "4:1,3,4,9"), (("3", "8", "1", "3", "9"), "3:1,3,9"),
     (("5", "3", "1", "3", "9"), "3:1,3,9"), (("1", "-4"), "1:-4"), (("0", "1"), "0:")])
desafio(5, "hard", "rising_run_length",
    "Retorne o tamanho da maior sequência contígua de valores estritamente crescentes. Valores iguais interrompem a sequência. Para vetor vazio, retorne zero.",
    "Return the length of the longest contiguous strictly increasing run. Equal values end the run. Return zero for an empty array.",
    "int rising_run_length(const int *v, int n)", VETOR + 'printf("%d", rising_run_length(v, n));',
    [(("2", "4", "4", "1", "3", "6"), "3"), (("7", "7", "7"), "1"), (("-5", "0", "1"), "3"),
     ((), "0")])

# Busca e junção
desafio(6, "hard", "find_path_segment",
    "Procure um segmento inteiro em uma rota com segmentos separados por /. Retorne o índice do primeiro byte da primeira ocorrência. Ignore segmentos vazios. Se o alvo for vazio ou não existir, retorne -1.",
    "Find an entire segment of a /-separated route. Return the index of the first byte in the first match. Ignore empty segments. Return -1 for an empty or absent target.",
    "int find_path_segment(const char *rota, const char *alvo)",
    'printf("%d", find_path_segment(argv[1], argv[2]));',
    [(("sul/lago/lagoa", "lago"), "4"), (("neo//porto/", "porto"), "5"),
     (("lagoa", "lago"), "-1"), (("//", ""), "-1"), (("porto/porto", "porto"), "0")])
desafio(6, "medium", "compare_digit_counts",
    "Compare os textos pela quantidade de dígitos ASCII. Retorne -1 se o primeiro tiver menos dígitos, 0 em empate e 1 se tiver mais. O conteúdo dos dígitos e dos demais caracteres não afeta o empate.",
    "Compare text by the number of ASCII digits. Return -1 if the first has fewer digits, 0 for a tie, and 1 if it has more. The values of digits and other characters do not break a tie.",
    "int compare_digit_counts(const char *a, const char *b)",
    'printf("%d", compare_digit_counts(argv[1], argv[2]));',
    [(("b9", "ar03"), "-1"), (("red", "blue"), "0"), (("64t", "9"), "1"), (("", "0"), "-1")])
desafio(6, "medium", "copy_after_slash",
    "Copie para destino só o texto após a primeira barra /. Se ela não aparecer, produza uma string vazia. Com capacidade positiva, deixe espaço para o byte nulo. Com capacidade zero, preserve destino. Retorne a quantidade de bytes copiados. O resultado do exemplo mostra a quantidade seguida do texto.",
    "Copy to destination only the text after the first /. If there is no slash, produce an empty string. With positive capacity, reserve space for the null byte. With zero capacity, preserve the destination. Return the number of bytes copied. The example result shows the count followed by the text.",
    "int copy_after_slash(char *destino, int capacidade, const char *texto)",
    """
    char destino[64] = "intacto";
    int n = copy_after_slash(destino, atoi(argv[1]), argv[2]);
    printf("%d:%s", n, destino);
    """,
    [(("12", "leste/rio/alto"), "8:rio/alto"), (("3", "/porto"), "2:po"),
     (("5", "mapa"), "0:"), (("0", "/rio"), "0:intacto"), (("1", "/abc"), "0:")], extra=True)
desafio(6, "hard", "join_route_parts",
    "Monte uma rota em destino com os dois textos. Retire as barras finais da primeira parte e as iniciais da segunda. Insira uma única barra entre as duas partes se ambas ainda tiverem conteúdo. Preserve todo o restante. O destino tem espaço suficiente e é separado das entradas.",
    "Build a route in destination from two strings. Remove trailing slashes from the first part and leading slashes from the second. Place exactly one slash between them if both still have content. Keep everything else. Destination is large enough and separate from the inputs.",
    "void join_route_parts(char *destino, const char *a, const char *b)",
    'char destino[128]; join_route_parts(destino, argv[1], argv[2]); printf("%s", destino);',
    [(("norte///", "//cais"), "norte/cais"), (("//", "///fim/"), "fim/"),
     (("n//s/", "/"), "n//s"), (("", ""), "")])
desafio(6, "medium", "shared_tail_length",
    "Retorne quantos bytes os textos compartilham consecutivamente a partir do fim. Pare na primeira diferença ou ao atingir o início de um dos textos.",
    "Return the number of consecutive bytes the strings share from the end. Stop on a mismatch or the beginning of either string.",
    "int shared_tail_length(const char *a, const char *b)", 'printf("%d", shared_tail_length(argv[1], argv[2]));',
    [(("poste.csv", "inventario.csv"), "4"), (("azul", "azul"), "4"),
     (("ar", "mar"), "2"), (("", "ab"), "0"), (("a", "z"), "0")])

# Laços numéricos e recursão
inteiro(7, "easy", "budget_parcels",
    "Um pedido é dividido em lotes de 2, 4, 6 e assim por diante. Retorne quantos lotes inteiros cabem em saldo. Para saldo abaixo de 2, retorne zero.",
    "A delivery is divided into batches of 2, 4, 6 and so on. Return how many whole batches fit the budget. Return zero when the budget is below 2.",
    "saldo", [(("11",), "2"), (("12",), "3"), (("0",), "0"), (("20",), "4")])
inteiro(7, "medium", "drop_sum_by_three",
    "Use recursão para somar n, n-3, n-6 e assim por diante, até antes do primeiro termo não positivo. Retorne zero para n não positivo. Nos testes, n não passa de 120.",
    "Use recursion to sum n, n-3, n-6 and so on, stopping before the first nonpositive term. Return zero for nonpositive n. Tests use n no greater than 120.",
    "n", [(("8",), "15"), (("9",), "18"), (("1",), "1"), (("-2",), "0")])
inteiro(7, "medium", "square_side_after",
    "Retorne o menor inteiro não negativo cujo quadrado seja estritamente maior que a área fornecida. A área está entre -1 e 1000000.",
    "Return the smallest non-negative integer whose square is strictly larger than the given area. Area is between -1 and 1000000.",
    "area", [(("16",), "5"), (("15",), "4"), (("0",), "1"), (("-1",), "0"),
             (("1000000",), "1001")], extra=True)
inteiro(7, "medium", "align_shifted_pulses",
    "Encontre o menor instante t entre 0 e 1000 em que t é múltiplo de a e t+deslocamento é múltiplo de b. Devolva -1 se não houver encontro. Os períodos são de 1 a 60 e o deslocamento vai de 0 a 60.",
    "Find the smallest time t from 0 through 1000 for which t is a multiple of a and t+offset is a multiple of b. Return -1 if none exists. Periods are 1 through 60 and the offset is 0 through 60.",
    "a b deslocamento", [(("3", "4", "1"), "3"), (("7", "8", "3"), "21"),
                        (("4", "6", "1"), "-1"), (("9", "10", "0"), "0"), (("59", "60", "59"), "-1")])
inteiro(7, "hard", "count_courier_routes",
    "Conte as sequências de passos de 1 e 3 que percorrem exatamente distancia. Dois passos de 3 consecutivos são proibidos. Considere a rota vazia para distância zero. Use recursão. A distância vai de 0 a 15.",
    "Count sequences of steps of 1 and 3 that cover exactly the given distance. Two consecutive steps of 3 are forbidden. Count the empty route for zero distance. Use recursion. Distance is 0 through 15.",
    "distancia", [(("7",), "7"), (("6",), "5"), (("3",), "2"), (("0",), "1")])

# Leitura de bits
inteiro(8, "medium", "flag_transition_count",
    "Conte as mudanças de estado entre bits vizinhos de um byte de oito bits. Compare as sete duplas adjacentes, sem ligar as duas pontas. A entrada vai de 0 a 255.",
    "Count state changes between neighboring bits of an eight-bit byte. Compare the seven adjacent pairs without wrapping around. Input is 0 through 255.",
    "byte", [(("170",), "7"), (("240",), "1"), (("129",), "2"), (("255",), "0"), (("0",), "0")])
inteiro(8, "hard", "swap_outer_pairs",
    "Troque o par dos dois bits mais significativos pelo par dos dois menos significativos. Preserve os quatro bits centrais e a ordem dentro de cada par. A entrada vai de 0 a 255.",
    "Swap the two highest bits as a pair with the two lowest bits as a pair. Preserve the four middle bits and order within each pair. Input is 0 through 255.",
    "byte", [(("129",), "66"), (("3",), "192"), (("60",), "60"), (("164",), "38"), (("255",), "255")])
inteiro(8, "easy", "toggle_control_flags",
    "Os quatro bits inferiores são controles. Inverta apenas os controles cujos bits correspondentes estiverem ligados em mascara. Preserve os quatro bits superiores, mesmo se estiverem marcados na máscara. Os números vão de 0 a 255.",
    "The four low bits are controls. Toggle only controls whose corresponding mask bits are set. Preserve the four high bits even if marked in the mask. Numbers are 0 through 255.",
    "byte mascara", [(("170", "255"), "165"), (("240", "7"), "247"), (("85", "3"), "86"), (("10", "240"), "10")])
inteiro(8, "easy", "lowest_active_channel",
    "Retorne o número do primeiro canal ativo ao examinar os bits do menos para o mais significativo, começando em zero. Retorne -1 se nenhum estiver ativo. A entrada vai de 0 a 255.",
    "Return the first active channel when scanning bits from least to most significant, numbered from zero. Return -1 when none is active. Input is 0 through 255.",
    "byte", [(("40",), "3"), (("128",), "7"), (("7",), "0"), (("0",), "-1")], extra=True)
inteiro(8, "medium", "channel_checksum_slot",
    "Some os índices dos bits ativos, numerando o menos significativo como zero. Retorne o resto dessa soma por quatro. A entrada vai de 0 a 255.",
    "Add the indices of active bits, numbering the least significant bit as zero. Return the remainder of that sum modulo four. Input is 0 through 255.",
    "byte", [(("129",), "3"), (("15",), "2"), (("16",), "0"), (("255",), "0"), (("0",), "0")])

# Fluxos de entrada
executavel(9, "medium", "stream_tag_lines",
    "Leia a entrada padrão e acrescente > no começo de cada linha, mesmo se a linha for vazia. Preserve os demais bytes e a presença ou ausência da quebra final. Para entrada vazia, não escreva nada.",
    "Read standard input and prefix each line with >, including empty lines. Preserve the other bytes and the presence or absence of the final newline. Print nothing for empty input.",
    [((), ">rio\n>\n>mar", "rio\n\nmar"), ((), ">\n", "\n"), ((), "", ""), ((), ">abc\n", "abc\n")],
    permitidas=("read", "write"))
executavel(9, "hard", "stream_crlf_to_lf",
    "Leia a entrada padrão. Converta cada retorno de carro (\\r) seguido de uma quebra de linha (\\n) em uma única quebra de linha. Preserve o retorno de carro antes de qualquer outro byte ou no fim da entrada.",
    "Read standard input. Convert each carriage return (\\r) followed by a line feed (\\n) into a single line feed. Preserve carriage returns before any other byte or at the end of input.",
    [((), "a\nb\rX\n", "a\r\nb\rX\r\n"), ((), "\r\n\r", "\r\r\n\r"),
     ((), "", ""), ((), "fim\r", "fim\r")], permitidas=("read", "write"))
executavel(9, "medium", "mask_stream_values",
    "Leia a entrada padrão e substitua por x os dígitos ASCII após o primeiro = de cada linha. Preserve o restante. A região a mascarar termina na quebra de linha ou no fim da entrada.",
    "Read standard input and replace ASCII digits after the first = on each line with x. Preserve everything else. Masking ends at the newline or end of input.",
    [((), "p1=xx\nid2=x=x", "p1=17\nid2=3=9"), ((), "42\n=\n=a", "42\n=\n=a"),
     ((), "x=xx", "x=00"), ((), "", "")], permitidas=("read", "write"))
executavel(9, "easy", "stream_first_chunk",
    "Copie a entrada padrão até antes do primeiro ponto e vírgula. Se ele não aparecer, copie todos os bytes. A saída contém apenas os bytes copiados.",
    "Copy standard input up to, but excluding, the first semicolon. If there is no semicolon, copy every byte. Output consists of only the copied bytes.",
    [((), "rio\nmar", "rio\nmar;serra"), ((), "", ";sem texto"), ((), "tudo", "tudo"), ((), "", "")],
    permitidas=("read", "write"), extra=True)
executavel(9, "hard", "stream_record_edges",
    "Para cada linha de texto da entrada padrão, escreva o primeiro e o último byte separados por :. Um único byte aparece nos dois lados. Para uma linha vazia, escreva só a quebra. Inclua quebra na saída de cada linha, mesmo se a última entrada não tiver. A entrada não contém bytes nulos.",
    "For each line of standard input, print its first and last bytes separated by :. Repeat a single byte on both sides. For an empty line, print only the newline. End each output line with a newline, even if the last input line lacks one. Input contains no null bytes.",
    [((), "s:l\n\nx:x\n", "sol\n\nx"), ((), "m:r\n", "mar\n"), ((), "", ""),
     ((), "\n", "\n")], permitidas=("read", "write"))

# Alocação
desafio(10, "medium", "make_calibration_steps",
    "Aloque n inteiros. Comece pelo valor inicio e some passo para obter o elemento seguinte, em ordem. Suporte passo negativo. Retorne NULL para n zero ou falha de alocação. n está entre 0 e 64 e os valores cabem em int.",
    "Allocate n integers. Start with start and add step to obtain successive elements in order. Accept a negative step. Return NULL for zero n or allocation failure. n is 0 through 64 and values fit int.",
    "int *make_calibration_steps(int inicio, int passo, int n)",
    """
    int n = atoi(argv[3]);
    int *v = make_calibration_steps(atoi(argv[1]), atoi(argv[2]), n);
    if (!v) {
        printf("NULL");
    } else {
        """ + MOSTRAR_VETOR + """
        free(v);
    }
    """,
    [(("4", "3", "4"), "4,7,10,13"), (("2", "-3", "3"), "2,-1,-4"),
     (("1", "3", "0"), "NULL"), (("8", "0", "2"), "8,8"), (("2147483647", "1", "1"), "2147483647")],
    permitidas=("malloc",))
desafio(10, "medium", "clone_text_core",
    "Aloque uma nova string com o texto sem o primeiro e o último byte. Para comprimento menor que 2, devolva uma string vazia alocada. Preserve a entrada e retorne NULL em falha de alocação.",
    "Allocate a new string containing the text without its first and last bytes. For lengths below 2, return an allocated empty string. Leave input intact and return NULL on allocation failure.",
    "char *clone_text_core(const char *texto)",
    """
    char *r = clone_text_core(argv[1]);
    if (!r) return 1;
    printf("%s", r);
    free(r);
    """,
    [(("banco",), "anc"), (("qp",), ""), (("z",), ""), (("",), ""), ((" a ",), "a")],
    extra=True, permitidas=("malloc",))
desafio(10, "medium", "allocate_zip_sums",
    "Aloque um vetor que contenha, em cada posição, a soma dos elementos correspondentes de a e b. Ambos têm n elementos. Retorne NULL para n zero ou falha. As somas cabem em int. Nos exemplos, n vem primeiro, seguido pelos valores de a e depois de b.",
    "Allocate an array whose entries are sums of corresponding elements from a and b. Both have n entries. Return NULL for zero n or allocation failure. Sums fit int. Examples show n, the entries of a, and then those of b.",
    "int *allocate_zip_sums(const int *a, const int *b, int n)",
    """
    int a[64], b[64];
    int n = atoi(argv[1]);
    for (int i = 0; i < n; ++i) {
        a[i] = atoi(argv[i + 2]);
        b[i] = atoi(argv[i + 2 + n]);
    }
    int *v = allocate_zip_sums(a, b, n);
    if (!v) {
        printf("NULL");
    } else {
        """ + MOSTRAR_VETOR + """
        free(v);
    }
    """,
    [(("3", "1", "-2", "9", "4", "2", "-3"), "5,0,6"), (("0",), "NULL"),
     (("1", "-6", "-2"), "-8"), (("2", "0", "5", "0", "0"), "0,5")],
    permitidas=("malloc",))
desafio(10, "hard", "copy_even_tokens",
    "Separe o texto pelo caractere :. Aloque um vetor de strings com os trechos de comprimento par e maior que zero, na ordem original. Aloque cada string e termine o vetor com NULL, mesmo se estiver vazio. Em falha, libere as alocações já feitas e retorne NULL.",
    "Split text on :. Allocate an array of the non-empty even-length fields, in order. Allocate each string and terminate the array with NULL, even if empty. On failure free allocated memory and return NULL.",
    "char **copy_even_tokens(const char *texto)",
    """
    char **r = copy_even_tokens(argv[1]);
    if (!r) return 1;
    for (int i = 0; r[i]; ++i) {
        printf("[%s]", r[i]);
        free(r[i]);
    }
    free(r);
    """,
    [(("sul::mesa:aa:fim",), "[mesa][aa]"), (("a:ccc",), ""), (("oi:ab:",), "[oi][ab]"),
     (("",), ""), (("zz",), "[zz]")],
    permitidas=("malloc", "free"))
desafio(10, "hard", "merge_reading_runs",
    "Mescle dois vetores já ordenados em ordem crescente em um novo vetor alocado. Preserve repetições e entradas. Devolva NULL se ambos forem vazios ou se a alocação falhar. Nos exemplos, aparecem os dois comprimentos, depois os elementos do primeiro e do segundo vetor.",
    "Merge two ascending arrays into a newly allocated array. Preserve duplicates and inputs. Return NULL if both are empty or allocation fails. Examples show both lengths followed by the entries of the first and second arrays.",
    "int *merge_reading_runs(const int *a, int na, const int *b, int nb)",
    """
    int a[64], b[64];
    int na = atoi(argv[1]), nb = atoi(argv[2]), n = na + nb;
    for (int i = 0; i < na; ++i) a[i] = atoi(argv[i + 3]);
    for (int i = 0; i < nb; ++i) b[i] = atoi(argv[i + na + 3]);
    int *v = merge_reading_runs(a, na, b, nb);
    if (!v) {
        printf("NULL");
    } else {
        """ + MOSTRAR_VETOR + """
        free(v);
    }
    """,
    [(("3", "2", "-1", "2", "4", "2", "3"), "-1,2,2,3,4"),
     (("0", "2", "-7", "9"), "-7,9"), (("1", "0", "42"), "42"),
     (("0", "0"), "NULL")], permitidas=("malloc",))

# Tipos e interfaces
CAIXA = ("caixa.h", """#ifndef CAIXA_H
#define CAIXA_H

struct s_caixa
{
    int x;
    int y;
    int largura;
    int altura;
};

#endif
""")
desafio(11, "medium", "move_box_inside",
    "Some dx e dy à posição da caixa e ajuste os dois resultados para mantê-la totalmente dentro de um painel de largura w e altura h. A origem é o canto superior esquerdo (0,0). Preserve largura e altura. A caixa cabe no painel e todos os números estão entre -1000 e 1000.",
    "Add dx and dy to the box position and clamp the results to keep it entirely inside a panel of width w and height h. The top-left corner is (0,0). Preserve width and height. The box fits the panel and values are between -1000 and 1000.",
    "void move_box_inside(struct s_caixa *caixa, int dx, int dy, int w, int h)",
    """
    struct s_caixa caixa = {atoi(argv[1]), atoi(argv[2]), atoi(argv[3]), atoi(argv[4])};
    move_box_inside(&caixa, atoi(argv[5]), atoi(argv[6]), atoi(argv[7]), atoi(argv[8]));
    printf("%d,%d:%dx%d", caixa.x, caixa.y, caixa.largura, caixa.altura);
    """,
    [(("1", "2", "3", "4", "5", "-7", "8", "9"), "5,0:3x4"),
     (("0", "0", "2", "2", "2", "3", "10", "10"), "2,3:2x2"),
     (("0", "0", "9", "3", "4", "11", "9", "7"), "0,4:9x3")], anexo=CAIXA)

FICHA = ("ficha.h", """#ifndef FICHA_H
#define FICHA_H

struct s_ficha
{
    int codigo;
    int saldo;
    int ativa;
};

#endif
""")
desafio(11, "easy", "expire_ticket",
    "Se a ficha estiver ativa e o saldo for menor ou igual a zero, marque-a como inativa e zere o saldo. Em todos os casos, preserve o código. Fichas já inativas ou com saldo positivo permanecem intactas. ativa vale 0 ou 1.",
    "If the ticket is active and its balance is zero or less, mark it inactive and zero the balance. Always preserve its code. Leave already inactive tickets and positive balances intact. active is 0 or 1.",
    "void expire_ticket(struct s_ficha *ficha)",
    """
    struct s_ficha ficha = {atoi(argv[1]), atoi(argv[2]), atoi(argv[3])};
    expire_ticket(&ficha);
    printf("%d,%d,%d", ficha.codigo, ficha.saldo, ficha.ativa);
    """,
    [(("8", "-3", "1"), "8,0,0"), (("7", "0", "1"), "7,0,0"), (("1", "-3", "0"), "1,-3,0"),
     (("17", "3", "1"), "17,3,1")], anexo=FICHA)

def cabecalho(nome, pt, en, fonte_teste, exemplos):
    DESAFIOS_NOVOS[nome] = Exercicio(
        nome, pt, en, (), tuple(caso(args, saida) for args, saida in exemplos),
        corpo_teste=fonte_teste, varios_arquivos=True, obrigatorios=(nome,),
    )
    _registrar(11, "medium", nome, False)


cabecalho("grid_dimensions.h",
    "Crie um cabeçalho com GRID_COLS valendo 7, GRID_ROWS valendo 4 e a macro GRID_INDEX(col, row). A macro calcula a posição linear de uma célula válida, contando a partir de zero e passando a linha inteira antes da próxima. As expressões dadas não têm efeitos colaterais.",
    "Create a header with GRID_COLS equal to 7, GRID_ROWS equal to 4, and the macro GRID_INDEX(col, row). The macro returns the linear index of a valid cell, starting at zero and traversing each row before the next. Input expressions have no side effects.",
    r'''
    #include "grid_dimensions.h"
    #include "grid_dimensions.h"
    #include <stdlib.h>
    #include <stdio.h>
    int main(int argc, char **argv) {
        (void)argc;
        printf("%d,%d:%d", GRID_COLS, GRID_ROWS, GRID_INDEX(atoi(argv[1]), atoi(argv[2])));
        return 0;
    }
    ''',
    [(("0", "0"), "7,4:0"), (("6", "3"), "7,4:27"), (("2", "1"), "7,4:9")])
cabecalho("event_window.h",
    "Crie um cabeçalho com enum e_window_kind. Defina WINDOW_REST como -1, WINDOW_WORK como 2 e WINDOW_CHECK como 5. Declare struct s_event_window com inicio e duracao do tipo unsigned int e tipo do tipo enum e_window_kind.",
    "Create a header declaring enum e_window_kind. Set WINDOW_REST to -1, WINDOW_WORK to 2 and WINDOW_CHECK to 5. Declare struct s_event_window with unsigned int fields inicio and duracao and a field tipo of type enum e_window_kind.",
    r'''
    #include "event_window.h"
    #include "event_window.h"
    #include <stdlib.h>
    #include <stdio.h>
    int main(int argc, char **argv) {
        (void)argc;
        struct s_event_window evento = {0, 0, WINDOW_REST};
        evento.inicio = (unsigned int)atoi(argv[1]);
        evento.duracao = (unsigned int)atoi(argv[2]);
        if (argv[3][0] == 'w') evento.tipo = WINDOW_WORK;
        if (argv[3][0] == 'c') evento.tipo = WINDOW_CHECK;
        printf("%u+%u:%d", evento.inicio, evento.duracao, evento.tipo);
        return 0;
    }
    ''',
    [(("3", "10", "r"), "3+10:-1"), (("19", "7", "w"), "19+7:2"), (("0", "0", "c"), "0+0:5")])
executavel(11, "hard", "inventory_labels",
    "Classifique cada argumento. Um texto começando por ! é P. Sem ! inicial, um texto terminando em ? é D. String vazia é - e os demais textos são N. Escreva os rótulos separados por ponto e termine com uma quebra. Entregue main.c, etiquetas.c e etiquetas.h. Declare e implemente char classificar_etiqueta(const char *texto) nos arquivos etiquetas.h e etiquetas.c, e chame-a em main.",
    "Classify each argument. Strings starting with ! are P. Without the leading !, strings ending with ? are D. Empty strings are - and all others are N. Print labels separated by dots and end with a newline. Submit main.c, etiquetas.c, and etiquetas.h. Declare and implement char classificar_etiqueta(const char *text) in etiquetas.h and etiquetas.c and call it from main.",
    [(("!cabo", "lote?", "", "vidro"), "P.D.-.N\n"), (("!?", "?", "!"), "P.D.P\n"),
     ((), "\n"), (("",), "-\n")], varios=True, obrigatorios=("main.c", "etiquetas.c", "etiquetas.h"))

# Funções passadas por ponteiros
FILTRO_ESTADO = """
static int chamadas, modo;
static int seleciona(int valor) {
    chamadas++;
    if (modo == 'n') return valor < 0;
    return valor % 2 != 0;
}
"""
TRANSFORMAR = """
static int chamadas, modo;
static int ajustar(int valor) {
    chamadas++;
    if (modo == 'd') return valor * 2;
    return -valor;
}
"""
COMPARAR_VIZINHOS = """
static int chamadas, modo;
static int aprovar(int a, int b) {
    chamadas++;
    if (modo == 'c') return a < b;
    return (a % 2 != 0) == (b % 2 != 0);
}
"""
PONTUAR = """
static int chamadas, modo;
static int pontuar(int valor) {
    chamadas++;
    if (modo == 'm') return -valor;
    if (valor < 0) return -valor;
    return valor;
}
"""
COMBINAR_PARES = """
static int chamadas, modo;
static int juntar(int a, int b) {
    chamadas++;
    if (modo == 's') return a + b;
    return a - b;
}
"""
VETOR_COM_MODO = """
    modo = argv[1][0];
    int v[64];
    int n = argc - 2;
    for (int i = 0; i < n; ++i) v[i] = atoi(argv[i + 2]);
"""
desafio(12, "medium", "find_first_state",
    "Percorra o vetor em ordem e chame aceita uma vez por valor até a primeira resposta diferente de zero. Retorne o índice desse valor ou -1 se todos forem rejeitados. No teste, n seleciona negativos e i seleciona ímpares; o resultado inclui o número de chamadas.",
    "Scan in order and call accepts once per value until it returns nonzero. Return that index or -1 if all are rejected. In examples, n selects negatives and i selects odd numbers; the result also shows callback calls.",
    "int find_first_state(const int *v, int n, int (*aceita)(int))",
    VETOR_COM_MODO + """
    int i = find_first_state(v, n, seleciona);
    printf("%d:%d", i, chamadas);
    """,
    [(("n", "5", "-1", "-3"), "1:2"), (("i", "2", "4"), "-1:2"), (("n",), "-1:0"),
     (("i", "-3", "1"), "0:1")], preludio=FILTRO_ESTADO)
desafio(12, "hard", "apply_until_limit",
    "Chame ajustar em cada valor, na ordem. Substitua um valor apenas se o resultado for menor ou igual ao limite. No primeiro resultado acima do limite, pare sem alterar aquele elemento ou os seguintes. Retorne a quantidade alterada. Nos exemplos, o modo d dobra e i inverte o sinal. O modo e o limite vêm primeiro.",
    "Call adjust on each value in order. Replace a value only when the result is at most the limit. Stop on the first result above it and leave that entry and the rest intact. Return the number updated. In examples, d doubles and i negates. Mode and limit come first.",
    "int apply_until_limit(int *v, int n, int limite, int (*ajustar)(int))",
    """
    modo = argv[1][0];
    int v[64];
    int n = argc - 3;
    for (int i = 0; i < n; ++i) v[i] = atoi(argv[i + 3]);
    int alterados = apply_until_limit(v, n, atoi(argv[2]), ajustar);
    printf("%d:%d:", alterados, chamadas);
    """ + MOSTRAR_VETOR,
    [(("d", "7", "1", "3", "4", "2"), "2:3:2,6,4,2"), (("i", "0", "-2", "3"), "0:1:-2,3"),
     (("i", "2", "-2", "2"), "2:2:2,-2"), (("d", "4"), "0:0:")], preludio=TRANSFORMAR)
desafio(12, "medium", "count_approved_neighbors",
    "Chame aprovar uma vez para cada par de vizinhos do vetor, passando primeiro o elemento à esquerda. Retorne quantos pares receberam resposta diferente de zero. No teste, c verifica se o valor sobe e p verifica se a paridade é a mesma.",
    "Call approves once for every adjacent pair, passing the left entry first. Return how many pairs receive a nonzero answer. In the examples, c checks for a rise and p for equal parity.",
    "int count_approved_neighbors(const int *v, int n, int (*aprovar)(int, int))",
    VETOR_COM_MODO + """
    int resultado = count_approved_neighbors(v, n, aprovar);
    printf("%d:%d", resultado, chamadas);
    """,
    [(("c", "1", "4", "2", "3"), "2:3"), (("p", "5", "-3", "0", "2"), "2:3"),
     (("c", "7"), "0:0"), (("p",), "0:0")], preludio=COMPARAR_VIZINHOS, extra=True)
desafio(12, "medium", "choose_last_top_score",
    "Chame pontuar uma vez por elemento, na ordem, e retorne o índice do último com pontuação máxima. Para vetor vazio, retorne -1. Nos exemplos, m inverte o sinal e a calcula o valor absoluto. As entradas vão de -1000 a 1000.",
    "Call score once per entry, in order, and return the index of the last entry with the maximum score. Return -1 for an empty array. In examples, m negates and a uses the absolute value. Values are between -1000 and 1000.",
    "int choose_last_top_score(const int *v, int n, int (*pontuar)(int))",
    VETOR_COM_MODO + """
    int i = choose_last_top_score(v, n, pontuar);
    printf("%d:%d", i, chamadas);
    """,
    [(("m", "1", "-4", "0", "-4"), "3:4"), (("a", "-7", "2", "7"), "2:3"), (("a",), "-1:0"),
     (("m", "8"), "0:1")], preludio=PONTUAR)
desafio(12, "hard", "join_pairs_in_place",
    "Combine os pares de posições (0,1), (2,3) e assim por diante com a função juntar. Grave os resultados em ordem no início do vetor. Se sobrar um valor sem par, copie-o após os resultados. Retorne o novo comprimento. Nos exemplos, s soma e d subtrai o segundo do primeiro.",
    "Combine index pairs (0,1), (2,3) and so on with the join callback. Write results in order at the start of the array. Copy a leftover unpaired entry after them. Return the new length. In examples, s adds and d subtracts the second from the first.",
    "int join_pairs_in_place(int *v, int n, int (*juntar)(int, int))",
    VETOR_COM_MODO + """
    n = join_pairs_in_place(v, n, juntar);
    printf("%d:%d:", n, chamadas);
    """ + MOSTRAR_VETOR,
    [(("d", "4", "1", "6", "2", "7"), "3:2:3,4,7"), (("s", "3", "5", "-8", "2"), "2:2:8,-6"),
     (("s", "4"), "1:0:4"), (("s",), "0:0:")], preludio=COMBINAR_PARES)

# Nós e árvores
LISTA_NOVA = ("fila.h", """#ifndef FILA_H
#define FILA_H

struct s_fila
{
    int valor;
    struct s_fila *seguinte;
};

#endif
""")
MONTAR_LISTA = """
    struct s_fila nos[64];
    int n = argc - 1;
    for (int i = 0; i < n; ++i) {
        nos[i].valor = atoi(argv[i + 1]);
        nos[i].seguinte = i + 1 < n ? &nos[i + 1] : NULL;
    }
    struct s_fila *inicio = n ? nos : NULL;
"""
desafio(13, "medium", "list_first_descent",
    "Percorra a lista e retorne o índice a partir de zero do primeiro nó com valor menor que o do nó anterior. O primeiro nó não é comparado. Retorne -1 se não houver descida.",
    "Walk the list and return the zero-based index of the first node with a lower value than its predecessor. The first node is not compared. Return -1 if there is no descent.",
    "int list_first_descent(const struct s_fila *inicio)",
    MONTAR_LISTA + 'printf("%d", list_first_descent(inicio));',
    [(("3", "3", "1", "7"), "2"), (("-3", "2", "2"), "-1"), (("9", "4"), "1"), ((), "-1")],
    anexo=LISTA_NOVA)
desafio(13, "hard", "list_swap_neighbor_values",
    "Troque os valores dos nós vizinhos em pares, começando pelo primeiro e segundo, depois pelo terceiro e quarto. Preserve a ordem e os endereços dos nós. Se sobrar o último nó, preserve seu valor.",
    "Swap neighboring node values in pairs, starting with first and second, then third and fourth. Preserve node order and addresses. Leave any final unpaired value unchanged.",
    "void list_swap_neighbor_values(struct s_fila *inicio)",
    MONTAR_LISTA + """
    list_swap_neighbor_values(inicio);
    for (int i = 0; i < n; ++i) {
        if (nos[i].seguinte != (i + 1 < n ? &nos[i + 1] : NULL)) return 1;
        if (i) printf(",");
        printf("%d", nos[i].valor);
    }
    """,
    [(("6", "2", "9", "-6", "3"), "2,6,-6,9,3"), (("5", "5"), "5,5"), (("7",), "7"), ((), "")],
    anexo=LISTA_NOVA, extra=True)
desafio(13, "hard", "remove_negative_prefix",
    "Remova e libere apenas os nós negativos consecutivos no início. Atualize *inicio para o primeiro nó preservado ou NULL e retorne quantos foram removidos. Os nós foram alocados individualmente. Depois do primeiro valor não negativo, preserve todos os nós.",
    "Remove and free only consecutive negative nodes at the head. Update *head to the first retained node or NULL and return the number removed. Nodes were individually allocated. Keep every node after the first non-negative value.",
    "int remove_negative_prefix(struct s_fila **inicio)",
    """
    struct s_fila *inicio = NULL;
    for (int i = argc - 1; i >= 1; --i) {
        struct s_fila *p = malloc(sizeof(*p));
        if (!p) return 1;
        p->valor = atoi(argv[i]);
        p->seguinte = inicio;
        inicio = p;
    }
    printf("%d:", remove_negative_prefix(&inicio));
    while (inicio) {
        struct s_fila *proximo = inicio->seguinte;
        printf("%d", inicio->valor);
        if (proximo) printf(",");
        free(inicio);
        inicio = proximo;
    }
    """,
    [(("-1", "-7", "0", "-3", "5"), "2:0,-3,5"), (("-2", "-6"), "2:"),
     (("0", "-3"), "0:0,-3"), ((), "0:")], anexo=LISTA_NOVA, permitidas=("free",))
ARVORE_NOVA = ("ramo.h", """#ifndef RAMO_H
#define RAMO_H

struct s_ramo
{
    int valor;
    struct s_ramo *esquerda;
    struct s_ramo *direita;
};

#endif
""")
MONTAR_RAMO = """
    int mapa = atoi(argv[1]);
    struct s_ramo d = {4, NULL, NULL}, e = {-8, NULL, NULL}, f = {7, NULL, NULL};
    struct s_ramo b = {-2, &d, NULL}, c = {6, &e, &f}, a = {3, &b, &c};
    struct s_ramo *raiz = &a;
    if (mapa == 0) raiz = NULL;
    if (mapa == 1) {
        a.valor = 8;
        a.esquerda = NULL;
        a.direita = NULL;
    }
    if (mapa == 3) {
        a.valor = -5;
        a.direita = NULL;
        d.valor = 2;
    }
"""
MAPAS_RAMO_PT = (
    " Nos exemplos, 0 é a árvore vazia e 1 tem apenas a raiz de valor 8."
    " Em 2, a raiz é 3 e seus filhos são -2 e 6. O nó -2 tem filho esquerdo 4."
    " O nó 6 tem filhos -8 e 7. Em 3, a raiz -5 tem filho esquerdo -2, que tem filho esquerdo 2."
)
MAPAS_RAMO_EN = (
    " In examples, 0 is the empty tree and 1 has only a root of value 8."
    " In 2, the root is 3 and its children are -2 and 6. Node -2 has a left child of value 4."
    " Node 6 has children -8 and 7. In 3, root -5 has left child -2, which has left child 2."
)
desafio(13, "hard", "tree_even_depth_sum",
    "Some os valores dos nós de profundidade par. A raiz tem profundidade zero. A árvore pode estar vazia e as somas cabem em int." + MAPAS_RAMO_PT,
    "Sum nodes at even depth. The root is at depth zero. The tree may be empty and sums fit int." + MAPAS_RAMO_EN,
    "int tree_even_depth_sum(const struct s_ramo *raiz)",
    MONTAR_RAMO + 'printf("%d", tree_even_depth_sum(raiz));',
    [(("2",), "6"), (("3",), "-3"), (("1",), "8"), (("0",), "0")], anexo=ARVORE_NOVA)
desafio(13, "medium", "count_left_only_nodes",
    "Conte os nós que têm filho à esquerda e nenhum filho à direita. Para árvore vazia, retorne zero." + MAPAS_RAMO_PT,
    "Count nodes with a left child and no right child. Return zero for an empty tree." + MAPAS_RAMO_EN,
    "int count_left_only_nodes(const struct s_ramo *raiz)",
    MONTAR_RAMO + 'printf("%d", count_left_only_nodes(raiz));',
    [(("2",), "1"), (("3",), "2"), (("1",), "0"), (("0",), "0")], anexo=ARVORE_NOVA)


# Relatos públicos do exame final e listas de preparação da comunidade.
# https://github.com/EricaSugui/Piscina42SP/tree/master/FinalExam
# https://alexkassil.github.io/piscine/2017/07/21/Piscine-Exam-Final.html
# https://medium.com/@jazzinthesun/a-dip-in-the-piscine-42-singapore-fa50510b06b1
# https://ujustar.tistory.com/11
# https://www.reddit.com/r/42_school/comments/1rotqnd/if_you_stop_piscine_after_a_week_does_it_count_as/
# https://www.reddit.com/r/42_school/comments/1s687ql/42_piscine_last_exam/
# https://github.com/BTahraoui/1337_Pool#exam_f--final-exam-preparation-
executavel(2, "easy", "show_last_argument",
    "Escreva o último argumento após o nome do programa, seguido de uma quebra de linha. Sem argumentos, escreva só a quebra.",
    "Print the last argument after the program name, followed by a newline. With no arguments, print only the newline.",
    [(("rio", "lua cheia"), "lua cheia\n"), (("unico",), "unico\n"),
     (("a", ""), "\n"), ((), "\n")])
executavel(2, "easy", "print_first_word",
    "Se receber exatamente um texto, ignore espaços e tabulações iniciais. Escreva a primeira palavra, que termina no próximo espaço, tabulação ou fim do texto. Em todos os casos, termine com uma quebra de linha.",
    "With exactly one string, skip leading spaces and tabs. Print the first word up to the next space, tab, or end of the string. Always finish with a newline.",
    [((" \tmar azul",), "mar\n"), (("ilha\tponte",), "ilha\n"), (("sol",), "sol\n"),
     ((" \t",), "\n"), ((), "\n"), (("a", "b"), "\n")])
executavel(2, "easy", "find_letter",
    "Receba um texto e um argumento de um byte. Escreva esse byte somente se ele aparecer no texto. Termine sempre com uma quebra de linha. Se a quantidade de argumentos ou o tamanho do segundo estiver incorreto, escreva só a quebra.",
    "Take a string and a single-byte argument. Print that byte if it appears in the string. Always finish with a newline. With the wrong number of arguments or a second argument of the wrong length, print only the newline.",
    [(("janela", "a"), "a\n"), (("janela", "Z"), "\n"), (("A", "A"), "A\n"),
     (("", "x"), "\n"), (("texto", ""), "\n"), (("texto", "te"), "\n"), ((), "\n")])
desenho(0, "medium", "fizz_buzz",
    "Escreva os números de 1 a n, um por linha. Escreva Fizz para múltiplos de 3, Buzz para múltiplos de 5 e FizzBuzz para múltiplos dos dois. Para n igual a zero, a saída fica vazia. n vai de 0 a 100.",
    "Print the numbers from 1 through n, one per line. Use Fizz for multiples of 3, Buzz for multiples of 5, and FizzBuzz for multiples of both. For zero, print nothing. n ranges from 0 to 100.",
    "n", [(("5",), "1\n2\nFizz\n4\nBuzz\n"),
          (("16",), "1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n16\n"),
          (("0",), ""), (("34",), "1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n16\n17\nFizz\n19\nBuzz\nFizz\n22\n23\nFizz\nBuzz\n26\nFizz\n28\n29\nFizzBuzz\n31\n32\nFizz\n34\n")])
executavel(2, "medium", "repeat_letters",
    "Com um argumento, escreva cada letra ASCII tantas vezes quanto sua posição no alfabeto, preservando a caixa. A ou a aparece uma vez, B ou b duas vezes e assim por diante. Copie cada outro byte uma vez. Termine sempre com quebra de linha. Com outra quantidade de argumentos, escreva só a quebra.",
    "With one argument, repeat each ASCII letter according to its alphabet position, preserving case. A or a appears once, B or b twice, and so on. Copy other bytes once. Always finish with a newline. With the wrong argument count, print only the newline.",
    [(("aB-c!",), "aBB-ccc!\n"), (("Z.",), "Z" * 26 + ".\n"),
     (("9 _",), "9 _\n"), (("",), "\n"), (("a", "b"), "\n")])
desafio(1, "medium", "rotate_letters",
    "Avance cada letra ASCII shift posições no alfabeto, voltando à primeira quando passar da última. Preserve a caixa e os outros bytes. Altere o vetor recebido. shift vai de 0 a 25.",
    "Advance each ASCII letter by shift alphabet positions, wrapping at the end. Preserve case and all other bytes. Modify the supplied array in place. shift ranges from 0 to 25.",
    "void rotate_letters(char *text, unsigned int shift)",
    'rotate_letters(argv[1], (unsigned int)atoi(argv[2])); fputs(argv[1], stdout);',
    [(("Az-Zz!", "1"), "Ba-Aa!"), (("Abc No?", "13"), "Nop Ab?"), (("B9a", "25"), "A9z"),
     (("xyz", "0"), "xyz"), (("", "2"), "")])
desafio(1, "medium", "reverse_text",
    "Inverta a ordem dos bytes do texto no próprio vetor e retorne o endereço recebido. Preserve o terminador nulo na última posição.",
    "Reverse the bytes of the string in place and return the original address. Keep the null terminator at the end.",
    "char *reverse_text(char *text)",
    'char *result = reverse_text(argv[1]); printf("%d|%s", result == argv[1], argv[1]);',
    [(("casa!",), "1|!asac"), (("ab",), "1|ba"), (("x",), "1|x"), (("",), "1|")])
desafio(1, "medium", "replace_characters",
    "Troque todas as ocorrências de from por to no próprio texto. Os dois parâmetros são bytes diferentes de zero. Retorne a quantidade de ocorrências encontradas, inclusive quando os bytes forem iguais.",
    "Replace every occurrence of from with to in place. Both parameters are nonzero bytes. Return the number of matches, including when the bytes are equal.",
    "unsigned int replace_characters(char *text, char from, char to)",
    'unsigned int count = replace_characters(argv[1], argv[2][0], argv[3][0]); printf("%u|%s", count, argv[1]);',
    [(("banana", "a", "."), "3|b.n.n."), (("a A a", " ", "_"), "2|a_A_a"),
     (("aba", "a", "a"), "2|aba"), (("ABC", "x", "y"), "0|ABC"), (("", "x", "y"), "0|")])
desafio(1, "medium", "invert_letter_case",
    "No próprio vetor, troque maiúsculas ASCII por minúsculas e minúsculas ASCII por maiúsculas. Preserve os demais bytes e o terminador.",
    "In place, change ASCII uppercase letters to lowercase and ASCII lowercase letters to uppercase. Preserve every other byte and the terminator.",
    "void invert_letter_case(char *text)", 'invert_letter_case(argv[1]); fputs(argv[1], stdout);',
    [(("aZ-09 Qx",), "Az-09 qX"), (("[]@AZ[az{",), "[]@az[AZ{"),
     (("123",), "123"), (("",), "")])
executavel(2, "medium", "intersect_characters",
    "Com dois textos ASCII, escreva os bytes do primeiro que também aparecem no segundo. Escreva cada byte no máximo uma vez, na ordem em que aparece pela primeira vez no primeiro texto. Termine sempre com quebra de linha. Se a quantidade de argumentos for diferente de dois, escreva só a quebra.",
    "With two ASCII strings, print the bytes from the first that also occur in the second. Print each byte at most once, following its first occurrence in the first string. Always finish with a newline. With the wrong argument count, print only the newline.",
    [(("banana!", "an?b"), "ban\n"), (("cab cab", "b c"), "cb \n"),
     (("Aa", "a"), "a\n"), (("rio", ""), "\n"), (("a",), "\n")])
executavel(2, "medium", "union_characters",
    "Com dois textos ASCII, escreva cada byte distinto na ordem da primeira ocorrência, percorrendo o primeiro texto seguido do segundo. Termine sempre com quebra de linha. Se a quantidade de argumentos for diferente de dois, escreva só a quebra.",
    "With two ASCII strings, print each distinct byte once in first-seen order, scanning the first string and then the second. Always finish with a newline. With the wrong argument count, print only the newline.",
    [(("banana", "abacate"), "bancte\n"), (("", "b b B"), "b B\n"),
     (("aba", "a"), "ab\n"), (("", ""), "\n"), ((), "\n")])
desenho(8, "medium", "show_byte_bits",
    "Escreva os oito bits de n, do mais significativo ao menos significativo. Inclua zeros à esquerda e termine no último bit. n vai de 0 a 255.",
    "Print the eight bits of n from most to least significant. Include leading zeroes and stop at the last bit. n ranges from 0 to 255.",
    "n", [(("5",), "00000101"), (("128",), "10000000"), (("0",), "00000000"), (("255",), "11111111")])
desafio(8, "medium", "exchange_byte_halves",
    "Retorne o byte obtido ao trocar os quatro bits de cima pelos quatro bits de baixo. Preserve a ordem dos bits dentro de cada metade.",
    "Return the byte obtained by swapping its upper four bits with its lower four bits. Preserve the bit order within each half.",
    "unsigned char exchange_byte_halves(unsigned char byte)",
    'printf("%u", (unsigned int)exchange_byte_halves((unsigned char)atoi(argv[1])));',
    [(("18",), "33"), (("240",), "15"), (("3",), "48"), (("0",), "0"), (("165",), "90")])
desafio(5, "medium", "maximum_value",
    "Retorne o maior valor do vetor de inteiros. Se size for zero, retorne zero. O vetor pode ser NULL quando size for zero.",
    "Return the largest integer in the array. If size is zero, return zero. The array may be NULL when size is zero.",
    "int maximum_value(const int *values, unsigned int size)",
    """
    int values[32];
    for (int i = 1; i < argc; i++)
        values[i - 1] = atoi(argv[i]);
    printf("%d", maximum_value(argc > 1 ? values : NULL, (unsigned int)(argc - 1)));
    """,
    [(("3", "8", "1"), "8"), (("-12", "-2", "-7"), "-2"), (("7",), "7"),
     ((), "0"), (("1", "2147483647"), "2147483647")])
desafio(10, "hard", "format_decimal",
    "Aloque e retorne uma cadeia com a representação decimal de n. Use um sinal de menos para valores negativos, sem zeros à esquerda. Trate zero e todo o intervalo de int de 32 bits. Retorne NULL se a alocação falhar.",
    "Allocate and return a string containing the decimal form of n. Use a minus sign for negative values and omit leading zeroes. Support zero and the entire range of a 32-bit int. Return NULL on allocation failure.",
    "char *format_decimal(int n)",
    'char *text = format_decimal(atoi(argv[1])); if (!text) return 1; fputs(text, stdout); free(text);',
    [(("0",), "0"), (("-207",), "-207"), (("5000",), "5000"),
     (("-2147483648",), "-2147483648"), (("2147483647",), "2147483647")], permitidas=("malloc",))
executavel(2, "medium", "normalize_word_spaces",
    "Com um texto, separe as palavras por um único espaço. São separadores o espaço e a tabulação. Remova separadores do começo e do fim e preserve a ordem das palavras. Termine sempre com quebra de linha. Com outra quantidade de argumentos, escreva só a quebra.",
    "With one string, print its words separated by one space. Spaces and tabs act as delimiters. Drop leading and trailing delimiters and keep word order. Always finish with a newline. With the wrong argument count, print only the newline.",
    [((" \tduas\t\tpalavras  ",), "duas palavras\n"), (("um\tdois tres",), "um dois tres\n"),
     (("so",), "so\n"), (("   ",), "\n"), ((), "\n")])
executavel(2, "medium", "rotate_first_word",
    "Com um texto, passe a primeira palavra para depois de todas as outras. Use um espaço entre as palavras e nenhum nas pontas. Espaços e tabulações separam as palavras. Termine sempre com quebra de linha. Com outra quantidade de argumentos, escreva só a quebra.",
    "With one string, move its first word after all the others. Output one space between words and none at the ends. Spaces and tabs separate words. Always finish with a newline. With the wrong argument count, print only the newline.",
    [(("  uma\tduas tres ",), "duas tres uma\n"), (("sozinha",), "sozinha\n"),
     ((" \t",), "\n"), (("a b",), "b a\n"), (("a", "b"), "\n")])
desafio(1, "hard", "match_brackets",
    "Retorne 1 se parênteses (), colchetes [] e chaves {} estiverem corretamente aninhados. Cada fechamento deve corresponder à abertura ainda pendente mais recente. Ignore os demais bytes. A entrada tem até 512 bytes e o texto vazio vale 1.",
    "Return 1 if parentheses (), square brackets [], and braces {} are properly nested. Each closing delimiter must match the latest unmatched opening delimiter. Ignore other bytes. Input contains up to 512 bytes, and the empty string returns 1.",
    "int match_brackets(const char *text)", 'printf("%d", match_brackets(argv[1]));',
    [(("f(x[y]{z})",), "1"), (("([)]",), "0"), (("x]",), "0"), (("{{a}",), "0"),
     (("a + b",), "1"), (("",), "1"), (("[" * 256 + "]" * 256,), "1")])
executavel(2, "medium", "reverse_word_order",
    "Com um texto, escreva suas palavras em ordem inversa. Espaços e tabulações são separadores. Use um espaço entre as palavras e termine com uma quebra de linha. Se não receber exatamente um texto, escreva só a quebra.",
    "With one string, print its words in reverse order. Spaces and tabs act as delimiters. Put one space between words and finish with a newline. If exactly one string is not supplied, print only the newline.",
    [(("sol  e\tlua",), "lua e sol\n"), ((" \tmare\t  baixa ",), "baixa mare\n"),
     (("uma",), "uma\n"), (("\t ",), "\n"), ((), "\n"), (("a", "b"), "\n")])
executavel(7, "hard", "run_brainfuck",
    """Execute o programa Brainfuck recebido em um único argumento. Use 256 células de 8 bits, iniciadas em zero, e comece na célula 0.
Os comandos > e < movem a posição uma célula, com retorno circular nas pontas. Os comandos + e - somam ou subtraem 1 módulo 256. O ponto escreve o byte atual e a vírgula zera a célula. Em [, pule para depois do ] correspondente se a célula for zero. Em ], volte ao [ correspondente se a célula for diferente de zero. Ignore os demais bytes.
O argumento tem até 4096 bytes, com colchetes balanceados. Os programas terminam e só escrevem bytes ASCII. Sem exatamente um argumento, deixe a saída vazia. Escreva somente os bytes produzidos pelo programa.""",
    """Run the Brainfuck program supplied as the only argument. Use 256 zero-initialized 8-bit cells, starting at cell 0.
The > and < commands move one cell, wrapping at either end. The + and - commands add or subtract 1 modulo 256. A dot writes the current byte, and a comma clears the current cell. At [, skip past its matching ] if the cell is zero. At ], jump back to its matching [ if the cell is nonzero. Ignore all other bytes.
The argument has up to 4096 bytes and balanced brackets. Programs terminate and write only ASCII bytes. With the wrong argument count, leave the output empty. Print exactly the bytes produced by the program.""",
    [(("++++++++[>++++++++<-]>+.",), "A"), (("[+[+]-]++++++++++.",), "\n"),
     (("++[>+++[>+++<-]<-]>>----- ----.",), "\t"), (("<-+ +.>,.",), "\x01\x00"), (("abc",), ""), ((), "")])
executavel(2, "medium", "letter_frequencies",
    "Com um texto ASCII, conte as ocorrências de cada letra sem distinguir maiúsculas de minúsculas. Escreva a letra em minúscula, dois-pontos e a contagem em decimal. Use um espaço entre resultados e siga a ordem da primeira ocorrência. Ignore os bytes que não são letras. Termine sempre com quebra de linha, inclusive se a quantidade de argumentos for diferente de um.",
    "With one ASCII string, count occurrences of each letter case-insensitively. Print the lowercase letter, a colon, and its decimal count. Separate entries with spaces in first-seen order. Ignore nonletters. Always finish with a newline, including when the argument count is not one.",
    [(("Lua, SOL e lua",), "l:3 u:2 a:2 s:1 o:1 e:1\n"), (("bAaB!",), "b:2 a:2\n"),
     (("zyx",), "z:1 y:1 x:1\n"), (("Z" * 12,), "z:12\n"), (("123?",), "\n"), ((), "\n")])
executavel(5, "hard", "sort_words_by_length",
    "Com um texto de até 512 bytes ASCII, ordene as palavras da mais curta para a mais longa. Para palavras de mesmo comprimento, use a ordem crescente dos bytes ASCII. Espaços e tabulações separam as palavras. Preserve as repetições. Escreva um espaço entre palavras e uma quebra no fim. Se não houver exatamente um texto, escreva só a quebra.",
    "With one string of up to 512 ASCII bytes, sort its words from shortest to longest. Break ties in ascending ASCII byte order. Spaces and tabs separate words. Keep duplicates. Print one space between words and a final newline. With the wrong argument count, print only the newline.",
    [(("lua\t sol a mar",), "a lua mar sol\n"), ((" b Ab a bb a B ",), "B a a b Ab bb\n"),
     (("casa",), "casa\n"), ((" \t",), "\n"), ((), "\n")])
executavel(5, "hard", "label_islands",
    """Cada argumento é uma linha de um mapa retangular. São de 1 a 20 linhas, cada uma com 1 a 20 caracteres, formados por . (água) e # (terra). Uma ilha é um grupo de células de terra ligadas por cima, baixo, esquerda ou direita.
Numere as ilhas de 1 a 9, atribuindo o próximo número quando encontrar a primeira célula de uma ilha ao ler o mapa por linhas, da esquerda para a direita. A entrada contém no máximo nove ilhas. Escreva o mapa com cada # substituído pelo dígito da sua ilha. Termine cada linha com uma quebra. Sem linhas, deixe a saída vazia.""",
    """Each argument is one row of a rectangular map. There are 1 to 20 rows of 1 to 20 characters consisting of . (water) and # (land). An island is a group of land cells connected vertically or horizontally.
Number islands from 1 to 9, assigning the next number when you encounter an island's first cell in left-to-right row order. The input has at most nine islands. Print the map with each # replaced by its island digit. End each row with a newline. With no rows, leave the output empty.""",
    [(("##..#", ".#..#", "...#."), "11..2\n.1..2\n...3.\n"),
     (("#.", ".#"), "1.\n.2\n"), (("#.#", "###"), "1.1\n111\n"),
     (("...", "..."), "...\n...\n"), (("#.#.#", ".....", "#.#.#", ".....", "#.#.#"),
      "1.2.3\n.....\n4.5.6\n.....\n7.8.9\n"), ((), "")])
executavel(3, "hard", "add_decimal_strings",
    "Receba duas cadeias com inteiros decimais de até 256 dígitos cada. Cada valor pode começar com + ou - e pode ter zeros à esquerda. Escreva a soma exata, com sinal somente quando for negativa, sem zeros à esquerda e com quebra de linha. Com outra quantidade de argumentos, escreva só a quebra.",
    "Take two strings representing decimal integers of up to 256 digits each. Either may start with + or - and may contain leading zeroes. Print their exact sum with a sign only if negative, no extra leading zeroes, and a final newline. With the wrong argument count, print only the newline.",
    [(("99999999999999999999", "1"), "100000000000000000000\n"),
     (("-100000000000000000000", "1"), "-99999999999999999999\n"),
     (("+0017", "-00017"), "0\n"), (("-999", "-1"), "-1000\n"),
     (("-003", "+1000"), "997\n"), (("9", "-10"), "-1\n"),
     (("9" * 256, "1"), "1" + "0" * 256 + "\n"), ((), "\n")])
executavel(7, "hard", "longest_graph_cycle",
    """Cada argumento, no formato a-b, liga dois vértices distintos, identificados por A a H. As ligações valem nos dois sentidos e podem ser repetidas.
Encontre o maior ciclo simples, um percurso com pelo menos três vértices distintos em que a última aresta leva de volta ao primeiro. Escreva a quantidade de arestas desse ciclo, ou 0 se não houver ciclo. Termine com uma quebra de linha.""",
    """Each argument, in the form a-b, connects two distinct vertices labeled A through H. Edges are undirected and may be repeated.
Find the longest simple cycle, a route through at least three distinct vertices whose final edge leads back to the first. Print that cycle's edge count, or zero if there is no cycle. End with a newline.""",
    [(("A-B", "B-C", "C-A", "C-D"), "3\n"),
     (("A-B", "B-C", "C-D", "D-A", "A-C"), "4\n"),
     (("A-B", "B-A", "B-C"), "0\n"), (("A-B", "B-C", "C-A", "D-E", "E-F", "F-G", "G-D"), "4\n"),
     (("A-B", "B-C", "C-D", "D-E", "E-F", "F-G", "G-H", "H-A"), "8\n"), ((), "0\n")])
desafio(8, "hard", "md5_text",
    "Calcule o MD5 dos bytes de text, sem incluir o terminador, conforme a seção 3 da RFC 1321. Grave os 32 dígitos hexadecimais minúsculos e o terminador em out, que tem espaço para 33 bytes e não se sobrepõe a text. A entrada tem até 1024 bytes.",
    "Compute the MD5 digest of text up to its terminator according to RFC 1321 section 3. Store 32 lowercase hexadecimal digits and the terminator in out, which has room for 33 bytes and does not overlap text. Input contains up to 1024 bytes.",
    "void md5_text(const char *text, char out[33])",
    """
    char out[34];
    memset(out, '!', sizeof(out));
    md5_text(argv[1], out);
    if (out[32] != '\\0' || out[33] != '!')
        return 1;
    fputs(out, stdout);
    """,
    [(("lago",), "f9397c0b3e304f4906529b2922644cd2"),
     (("",), "d41d8cd98f00b204e9800998ecf8427e"), (("abc",), "900150983cd24fb0d6963f7d28e17f72"),
     (("a" * 55,), "ef1772b6dff9a122358552954ad0df65"),
     (("a" * 56,), "3b0c8ac703f828b04c6c197006d17218"),
     (("a" * 64,), "014842d480b571495a4a0363793f7367"),
     (("a" * 1024,), "c9a34cfc85d982698c6ac89f76071abd")])
desafio(3, "medium", "parse_ascii_decimal",
    "Implemente a conversão decimal de atoi em locale C. Ignore os espaços em branco ASCII iniciais, códigos 9 a 13 e 32. Aceite um único sinal opcional antes dos dígitos e pare no primeiro byte que não seja dígito. Retorne zero quando não houver dígitos. O resultado cabe em int de 32 bits.",
    "Implement atoi's decimal conversion in the C locale. Skip leading ASCII whitespace, codes 9 through 13 and 32. Accept one optional sign before the digits and stop at the first nondigit. Return zero if no digits are read. The result fits a 32-bit int.",
    "int parse_ascii_decimal(const char *text)", 'printf("%d", parse_ascii_decimal(argv[1]));',
    [(("\t\n\v\f\r -71m",), "-71"), ((" +0042",), "42"), (("--4",), "0"),
     (("+ 4",), "0"), (("-2147483648",), "-2147483648"), (("2147483647",), "2147483647"),
     (("0xA",), "0"), (("",), "0")])

executavel(2, "medium", "match_subsequence",
    "Receba dois textos. Escreva o primeiro se todos os seus bytes ocorrerem no segundo na mesma ordem, mesmo que existam bytes extras entre eles. Cada posição do segundo texto só pode ser usada uma vez. Termine sempre com uma quebra de linha. Com outra quantidade de argumentos, escreva só a quebra.",
    "Take two strings. Print the first if all its bytes occur in the second in the same order, allowing extra bytes between matches. Each position in the second string can be used once. Always finish with a newline. With the wrong argument count, print only the newline.",
    [(("lua", "_l--u**a"), "lua\n"), (("abc", "acb"), "\n"),
     (("aac", "abc"), "\n"), (("aaa", "abaca"), "aaa\n"), (("", "abc"), "\n"), ((), "\n")])

executavel(0, "easy", "print_literal_a",
    "Em qualquer execução, a saída deve conter a letra a minúscula e uma quebra de linha. Use a mesma saída com qualquer quantidade ou conteúdo de argumentos.",
    "In every run, print one lowercase a followed by a newline. Use the same output regardless of the number or contents of the arguments.",
    [(("areia",), "a\n"), (("rio",), "a\n"), ((), "a\n"), (("um", "dois"), "a\n")])
executavel(2, "easy", "show_first_argument",
    "Escreva o argumento imediatamente após o nome do programa, seguido de uma quebra de linha. Ignore os argumentos posteriores. Sem argumentos, escreva só a quebra.",
    "Print the argument immediately after the program name, followed by a newline. Ignore subsequent arguments. With no arguments, print only the newline.",
    [(("rio claro", "lua"), "rio claro\n"), (("ilha",), "ilha\n"), (("", "lua"), "\n"), ((), "\n")])
desafio(10, "hard", "split_ascii_whitespace",
    """Separe text nos espaços em branco ASCII de códigos 9 a 13 e 32. Pule trechos vazios entre separadores. Aloque cada palavra com seu terminador e um vetor de ponteiros terminado por NULL. Se não houver palavras, aloque um vetor cujo primeiro elemento é NULL. Se uma alocação falhar, libere o que já alocou e retorne NULL. Preserve a entrada. O teste imprime cada palavra entre colchetes.""",
    """Split text on ASCII whitespace bytes 9 through 13 and 32. Skip empty fields. Allocate each word with its terminator and a NULL-terminated pointer array. With no words, allocate an array containing just NULL. If allocation fails, free previous allocations and return NULL. Preserve the input. The grader prints each word inside square brackets.""",
    "char **split_ascii_whitespace(const char *text)",
    """
    char **words = split_ascii_whitespace(argv[1]);
    if (!words)
        return 1;
    for (unsigned int i = 0; words[i]; i++) {
        printf("[%s]", words[i]);
        free(words[i]);
    }
    free(words);
    """,
    [((" \tlinha\ncom  partes ",), "[linha][com][partes]"), (("a\rb\vc\fd",), "[a][b][c][d]"),
     (("lua|sol",), "[lua|sol]"), (("\t \n",), ""), (("",), "")], permitidas=("malloc", "free"))
desafio(13, "hard", "sort_linked_list",
    """Reordene os nós da lista de acordo com before(a, b), que retorna um valor diferente de 0 quando a deve aparecer antes de b. Preserve a ordem relativa dos nós equivalentes. Retorne o início da lista reordenada, ou NULL para a lista vazia. Altere apenas os ponteiros proximo dos nós. O primeiro valor de teste é a para ordem crescente ou d para decrescente. Os demais são os valores dos nós.""",
    """Reorder the list nodes according to before(a, b), which returns nonzero when a belongs before b. Keep the relative order of equivalent nodes. Return the new head, or NULL for an empty list. Modify only the nodes' proximo links. The first test argument is a for ascending or d for descending. The remaining arguments are the node values.""",
    "struct s_item *sort_linked_list(struct s_item *start, int (*before)(int, int))",
    """
    struct s_item items[32];
    for (int i = 2; i < argc; i++)
        items[i - 2] = (struct s_item){atoi(argv[i]), i + 1 < argc ? &items[i - 1] : NULL};
    struct s_item *current = sort_linked_list(argc > 2 ? items : NULL, argv[1][0] == 'a' ? ascending : descending);
    unsigned int seen = 0;
    int last_value = 0;
    int last_position = -1;
    for (int i = 2; i < argc; i++) {
        int position = 0;
        while (position < argc - 2 && current != &items[position])
            position++;
        if (position == argc - 2 || seen & (1u << position))
            return 1;
        if (current->valor != atoi(argv[position + 2]))
            return 1;
        if (i > 2 && last_value == current->valor && last_position > position)
            return 1;
        seen |= 1u << position;
        last_position = position;
        last_value = current->valor;
        printf(i == 2 ? "%d" : " %d", current->valor);
        current = current->proximo;
    }
    return current != NULL;
    """,
    [(("a", "9", "2", "-1", "2"), "-1 2 2 9"), (("d", "0", "4", "0", "-3"), "4 0 0 -3"),
     (("a", "6"), "6"), (("d", "2", "2", "2"), "2 2 2"), (("a",), "")],
    anexo=ITEM, preludio="""
    static int ascending(int a, int b) { return a < b; }
    static int descending(int a, int b) { return a > b; }
    """)
desafio(13, "medium", "visit_linked_list",
    """Percorra a lista da cabeça à cauda e chame visit uma vez por nó, passando o endereço de valor. A função visit pode alterar esse valor. Preserve os vínculos entre os nós. Uma lista vazia não faz chamadas. O teste mostra os valores finais na ordem da lista e, depois da barra vertical, a quantidade de chamadas.""",
    """Walk the list from head to tail and call visit exactly once per node with the address of valor. The callback may update the value. Preserve the node links. An empty list makes no calls. The grader prints the final values in list order, then a vertical bar and the callback count.""",
    "void visit_linked_list(struct s_item *start, void (*visit)(int *))",
    """
    struct s_item items[32];
    for (int i = 1; i < argc; i++)
        items[i - 1] = (struct s_item){atoi(argv[i]), i + 1 < argc ? &items[i] : NULL};
    visit_linked_list(argc > 1 ? items : NULL, add_position);
    for (int i = 1; i < argc; i++) {
        if (items[i - 1].proximo != (i + 1 < argc ? &items[i] : NULL))
            return 1;
        printf(i == 1 ? "%d" : " %d", items[i - 1].valor);
    }
    printf("|%d", calls);
    """,
    [(("2", "0", "4"), "3 2 7|3"), (("-1", "0"), "0 2|2"), (("7",), "8|1"), ((), "|0")],
    anexo=ITEM, preludio="""
    static int calls;
    static void add_position(int *value) { *value += ++calls; }
    """)


# Exercícios dos exames semanais e das listas comunitárias de preparação.
# https://github.com/AlexandreDesponds/42-Piscine-C/tree/master/Exam
# https://github.com/BTahraoui/1337_Pool#exams
# https://github.com/gcamerli/examshell
executavel(0, "easy", "decimal_countdown",
    "Escreva os dígitos decimais em ordem decrescente, de 9 a 0, sem separadores. Termine com uma quebra de linha. Ignore os argumentos.",
    "Print the decimal digits in descending order from 9 to 0 without separators. End with a newline. Ignore arguments.",
    [((), "9876543210\n"), (("3",), "9876543210\n")])
executavel(0, "easy", "show_decimal_digits",
    "Escreva todos os dígitos decimais em ordem crescente, sem separadores. Termine com uma quebra de linha. Ignore os argumentos.",
    "Print the decimal digits in ascending order without separators. End with a newline. Ignore arguments.",
    [((), "0123456789\n"), (("3",), "0123456789\n")])
executavel(0, "easy", "alternate_alphabet_case",
    "Escreva o alfabeto ASCII em ordem crescente. Use minúsculas nas posições ímpares e maiúsculas nas pares, começando por aB. Termine com uma quebra de linha, qualquer que seja a quantidade de argumentos.",
    "Print the ASCII alphabet in order. Use lowercase at odd positions and uppercase at even ones, beginning with aB. End with a newline regardless of the number of arguments.",
    [((), "aBcDeFgHiJkLmNoPqRsTuVwXyZ\n"), (("xyz",), "aBcDeFgHiJkLmNoPqRsTuVwXyZ\n")])
executavel(2, "medium", "show_last_word",
    "Com um argumento, escreva a última palavra. Espaços e tabulações separam palavras e podem aparecer nas pontas. Sempre termine com uma quebra de linha. Sem exatamente um argumento, escreva só a quebra.",
    "With one argument, print its last word. Spaces and tabs separate words and may appear at either end. Always end with a newline. With any other argument count, print just the newline.",
    [(("  sol\tlua  ",), "lua\n"), (("mar",), "mar\n"), (("a\tb",), "b\n"),
     ((" \t",), "\n"), (("",), "\n"), (("um", "dois"), "\n"), ((), "\n")])
executavel(2, "medium", "expand_word_spacing",
    "Com um argumento, escreva as palavras na mesma ordem com três espaços entre vizinhas. Espaços e tabulações separam palavras. Pule separadores no começo e no fim. Termine sempre com uma quebra de linha. Sem exatamente um argumento, escreva só a quebra.",
    "With one argument, print its words in order with three spaces between neighbors. Spaces and tabs separate words. Skip leading and trailing delimiters. Always end with a newline. With any other argument count, print just the newline.",
    [(("  uma\t\tduas tres ",), "uma   duas   tres\n"), (("uma",), "uma\n"),
     ((" \t",), "\n"), (("a", "b"), "\n"), ((), "\n")])
desafio(1, "medium", "alphabet_mirror",
    "Troque cada letra ASCII pela sua correspondente na ordem inversa do alfabeto. A vira Z, B vira Y, a vira z e assim por diante. Preserve a caixa e os demais bytes. Altere o próprio vetor.",
    "Replace each ASCII letter with its counterpart in the reversed alphabet. A becomes Z, B becomes Y, a becomes z, and so on. Preserve case and nonletter bytes. Modify the supplied array in place.",
    "void alphabet_mirror(char *text)", 'alphabet_mirror(argv[1]); fputs(argv[1], stdout);',
    [(("Abz 42!",), "Zya 42!"), (("aAzZ",), "zZaA"), (("mnMN",), "nmNM"),
     (("@[{}09",), "@[{}09"), (("",), "")])
desafio(1, "medium", "is_text_palindrome",
    "Retorne 1 se os bytes do texto forem iguais quando lidos de trás para frente e 0 caso contrário. Conte espaços, sinais e diferenças de caixa. Retorne 1 para texto vazio.",
    "Return 1 when the string has the same bytes in reverse order and 0 otherwise. Spaces, punctuation and letter case matter. Return 1 for an empty string.",
    "int is_text_palindrome(const char *text)", 'printf("%d", is_text_palindrome(argv[1]));',
    [(("radar",), "1"), (("ab ba",), "1"), (("Ada",), "0"),
     (("ab",), "0"), (("",), "1"), (("!",), "1")])
inteiro(3, "medium", "is_decimal_palindrome",
    "Retorne 1 se os dígitos decimais de n forem iguais na ordem inversa e 0 caso contrário. Zero vale 1 e números negativos valem 0. Trate todos os valores de int de 32 bits.",
    "Return 1 if the decimal digits of n are unchanged in reverse order and 0 otherwise. Zero returns 1 and negative values return 0. Support all 32-bit int values.",
    "n", [(("1221",), "1"), (("10",), "0"), (("-121",), "0"), (("0",), "1"),
          (("2147447412",), "1"), (("2147483647",), "0"), (("-2147483648",), "0")])
desafio(8, "medium", "reverse_byte_bits",
    "Inverta a ordem dos oito bits de byte, do mais significativo para o menos significativo. Retorne o byte resultante.",
    "Reverse the order of the eight bits of byte, from most to least significant. Return the resulting byte.",
    "unsigned char reverse_byte_bits(unsigned char byte)",
    'printf("%u", (unsigned int)reverse_byte_bits((unsigned char)atoi(argv[1])));',
    [(("13",), "176"), (("128",), "1"), (("240",), "15"), (("0",), "0"),
     (("129",), "129"), (("255",), "255")])
desafio(8, "medium", "is_power_of_two",
    "Retorne 1 se n for uma potência de 2 e 0 caso contrário. Inclua 1 como 2 elevado a zero. Considere todos os valores de unsigned int de 32 bits.",
    "Return 1 if n is a power of two and 0 otherwise. Include 1 as two to the power of zero. Support every 32-bit unsigned int value.",
    "int is_power_of_two(unsigned int n)", 'printf("%d", is_power_of_two((unsigned int)strtoul(argv[1], NULL, 10)));',
    [(("8",), "1"), (("12",), "0"), (("0",), "0"), (("1",), "1"),
     (("2147483648",), "1"), (("4294967295",), "0")])
inteiro(7, "medium", "sum_primes",
    "Some os números primos menores ou iguais a n. Retorne zero se n for menor que 2. A entrada vai de -10000 a 10000.",
    "Sum the prime numbers up to and including n. Return zero if n is below 2. Input ranges from -10000 through 10000.",
    "n", [(("11",), "28"), (("12",), "28"), (("2",), "2"), (("1",), "0"),
          (("-6",), "0"), (("10000",), "5736396")])
desafio(7, "medium", "greatest_common_divisor",
    "Retorne o maior divisor comum dos dois inteiros sem sinal. Se um for zero, retorne o outro. Para dois zeros, retorne zero.",
    "Return the greatest common divisor of the two unsigned integers. If one is zero, return the other. Return zero for two zeroes.",
    "unsigned int greatest_common_divisor(unsigned int a, unsigned int b)",
    'unsigned int a = strtoul(argv[1], NULL, 10), b = strtoul(argv[2], NULL, 10); printf("%u", greatest_common_divisor(a, b));',
    [(("81", "54"), "27"), (("17", "4"), "1"), (("0", "9"), "9"),
     (("9", "0"), "9"), (("0", "0"), "0"), (("4294967295", "65535"), "65535")])
desenho(7, "medium", "prime_factorization",
    "Escreva os fatores primos de n em ordem crescente, repetindo os fatores com multiplicidade maior que 1. Use * entre fatores. Para n igual a 1, escreva 1. Termine com uma quebra de linha. n vai de 1 a 1000000.",
    "Print the prime factors of n in ascending order, repeating factors according to their multiplicity. Put * between factors. For 1, print 1. Finish with a newline. n ranges from 1 to 1000000.",
    "n", [(("84",), "2*2*3*7\n"), (("1",), "1\n"), (("97",), "97\n"),
          (("49",), "7*7\n"), (("1024",), "2*2*2*2*2*2*2*2*2*2\n"),
          (("999983",), "999983\n")])
desafio(10, "hard", "format_integer_base",
    "Aloque e retorne uma cadeia que representa n na base fornecida, de 2 a 16. Use os dígitos minúsculos 0123456789abcdef, um sinal de menos se n for negativo e nenhum zero à esquerda. Zero vira 0. Retorne NULL se a base for inválida ou a alocação falhar. Trate todos os valores de int de 32 bits.",
    "Allocate and return a string representing n in the given base from 2 to 16. Use lowercase digits 0123456789abcdef, a minus sign for negative numbers, and no leading zeroes. Zero becomes 0. Return NULL for an invalid base or if allocation fails. Support all 32-bit int values.",
    "char *format_integer_base(int n, unsigned int base)",
    """
    char *text = format_integer_base(atoi(argv[1]), (unsigned int)atoi(argv[2]));
    if (text) { fputs(text, stdout); free(text); }
    else fputs("NULL", stdout);
    """,
    [(("255", "16"), "ff"), (("-10", "2"), "-1010"), (("0", "7"), "0"),
     (("-2147483648", "16"), "-80000000"), (("2147483647", "10"), "2147483647"),
     (("81", "3"), "10000"), (("1", "1"), "NULL"), (("1", "17"), "NULL")], permitidas=("malloc",))
desafio(8, "hard", "show_memory_rows",
    """Escreva até 16 bytes por linha, em duas colunas. Na primeira, escreva dois dígitos hexadecimais minúsculos por byte, juntando os bytes de dois em dois e separando os grupos com um espaço. Complete essa coluna com espaços até a largura de 39 caracteres. Depois de dois espaços, mostre os caracteres imprimíveis da linha (ASCII 32 a 126) e substitua os outros por ponto. Termine cada linha com uma quebra. Para size igual a zero, não há saída. Os bytes de teste são fornecidos em decimal.""",
    """Print up to 16 bytes per line in two columns. In the first, use two lowercase hexadecimal digits per byte, grouping two bytes together and placing one space between groups. Pad that column to 39 characters with spaces. After two spaces, print the line's printable characters (ASCII 32 through 126), using a period for each other byte. End each line with a newline. With size zero, print nothing. Test values give the bytes in decimal.""",
    "void show_memory_rows(const void *data, unsigned int size)",
    """
    unsigned char bytes[32];
    for (int i = 1; i < argc; i++)
        bytes[i - 1] = (unsigned char)atoi(argv[i]);
    show_memory_rows(bytes, (unsigned int)(argc - 1));
    """,
    [(("65", "66", "0", "255", "33"), "4142 00ff 21".ljust(39) + "  AB..!\n"),
     (("32", "126", "127"), "207e 7f".ljust(39) + "   ~.\n"), ((), ""),
     (("65",) * 16 + ("90",), " ".join(["4141"] * 8) + "  " + "A" * 16 + "\n" + "5a".ljust(39) + "  Z\n")],
    permitidas=("write",))
desafio(13, "hard", "remove_matching_nodes",
    """Remova e libere todos os nós cujo valor seja igual a target. Atualize a cabeça por meio de head. Mantenha a ordem e preserve os demais nós. A lista pode estar vazia. Cada nó foi alocado separadamente com malloc. No teste, o primeiro valor é o alvo e os demais são os nós da lista na ordem original.""",
    """Remove and free every node whose value equals target. Update the head through head. Keep the remaining nodes and their order. The list may be empty. Each node has been individually allocated with malloc. The grader uses the first value as the target and the remaining values as the original list.""",
    "void remove_matching_nodes(struct s_item **head, int target)",
    """
    struct s_item *head = NULL;
    struct s_item **tail = &head;
    for (int i = 2; i < argc; i++) {
        *tail = malloc(sizeof(**tail));
        if (!*tail) return 1;
        **tail = (struct s_item){atoi(argv[i]), NULL};
        tail = &(*tail)->proximo;
    }
    remove_matching_nodes(&head, atoi(argv[1]));
    int printed = 0;
    while (head) {
        struct s_item *next = head->proximo;
        printf(printed ? " %d" : "%d", head->valor);
        printed = 1;
        free(head);
        head = next;
    }
    """,
    [(("3", "3", "2", "3", "3", "5", "3"), "2 5"), (("7", "7", "7"), ""),
     (("4", "0", "-2"), "0 -2"), (("0",), ""), (("-1", "-1", "8", "8"), "8 8")],
    anexo=ITEM, permitidas=("free",))
executavel(2, "medium", "camel_to_snake",
    "Com um argumento, escreva o texto em minúsculas, acrescentando um sublinhado imediatamente antes de cada letra maiúscula, exceto na primeira posição. Preserve os dígitos. Cada argumento de teste contém apenas letras ASCII e dígitos. Termine sempre com uma quebra de linha. Sem exatamente um argumento, escreva só a quebra.",
    "With one argument, print it in lowercase, inserting an underscore before each uppercase letter except in the first position. Preserve digits. Input strings contain only ASCII letters and digits. Always end with a newline. With any other argument count, print just the newline.",
    [(("luzDoDia",), "luz_do_dia\n"), (("HTTP2Port",), "h_t_t_p2_port\n"),
     (("onda9",), "onda9\n"), (("A",), "a\n"), (("",), "\n"), ((), "\n")])
executavel(7, "hard", "evaluate_rpn",
    """Avalie uma expressão em notação polonesa inversa. Cada argumento contém um inteiro decimal com sinal opcional ou um operador entre +, -, *, / e %. Há até 64 argumentos. Para cada operador, use os dois últimos valores, com o primeiro deles como operando da esquerda, e guarde o resultado. A divisão trunca em direção a zero.
Ao fim, escreva o único resultado seguido de quebra de linha. Escreva Error com quebra se faltar operando, se sobrar mais de um valor, se houver divisão por zero, se encontrar um token inválido ou se um valor ou resultado sair da faixa de int de 32 bits.""",
    """Evaluate an expression in reverse Polish notation. Each argument is a decimal integer with an optional sign or one of +, -, *, /, and %. There are up to 64 arguments. For each operator, consume the two latest values, with the earlier one as the left operand, and save the result. Division truncates toward zero.
Print the sole result followed by a newline. Print Error and a newline if an operand is missing, more than one value remains, division by zero occurs, a token is invalid, or a value or result is outside the 32-bit int range.""",
    [(("4", "2", "-", "3", "*"), "6\n"), (("-7", "3", "/"), "-2\n"),
     (("-7", "3", "%"), "-1\n"), (("9", "0", "/"), "Error\n"), (("1", "+"), "Error\n"),
     (("1", "2"), "Error\n"), (("x",), "Error\n"), ((), "Error\n"),
     (("2147483647", "1", "+"), "Error\n"), (("-2147483648", "-1", "/"), "Error\n"),
     (("-2147483648",), "-2147483648\n"), (("+12", "3", "+"), "15\n")])
