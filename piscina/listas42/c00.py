from itertools import combinations
from string import ascii_lowercase, digits

from .base import Lista42

lista = Lista42("C00")
write = {"permitidas": ("write",), "includes": "<unistd.h>"}

lista.f("ft_putchar", "easy", "write caracteres",
    "Escreva o caractere c na saída padrão.", "Send the character c to standard output.",
    "void @(char c)", "@(argv[1][0]);", [(("q",), "q"), ((" ",), " "), (("\n",), "\n")],
    "write(1, &c, 1);", **write)

for nome, chars, pt, en in (
    ("ft_print_alphabet", ascii_lowercase, "Escreva as letras minúsculas de a até z.", "Print the lowercase letters from a through z."),
    ("ft_print_reverse_alphabet", ascii_lowercase[::-1], "Escreva as letras minúsculas de z até a.", "Print the lowercase letters from z through a."),
    ("ft_print_numbers", digits, "Escreva os dígitos de 0 até 9.", "Print the digits from 0 through 9."),
):
    comparacao, passo = "<=", "++"
    if nome == "ft_print_reverse_alphabet":
        comparacao, passo = ">=", "--"
    corpo = f"""
    char c;

    c = '{chars[0]}';
    while (c {comparacao} '{chars[-1]}')
    {{
        write(1, &c, 1);
        c{passo};
    }}
    """
    lista.f(nome, "easy", "write whiles caracteres",
        pt + " Use uma linha contínua sem quebra.", en + " Use a continuous line without a newline.",
        "void @(void)", "@();", [((), chars)], corpo, **write)

lista.f("ft_is_negative", "easy", "write condicoes",
    "Exiba N se n for negativo. Para zero ou valor positivo, exiba P.",
    "Emit N for a negative n. For zero or a positive value, emit P.",
    "void @(int n)", "@(atoi(argv[1]));", [(("-1",), "N"), (("0",), "P"), (("2",), "P")],
    """
    if (n < 0)
        write(1, "N", 1);
    else
        write(1, "P", 1);
    """, **write)

lista.f("ft_print_comb", "medium", "write whiles",
    "Mostre todas as trincas de dígitos estritamente crescentes, de 012 a 789. Separe as trincas com vírgula e espaço. "
    "A saída começa com 012, 013, 014 e termina com 689, 789, sem separador após 789.",
    "Print every strictly increasing triple of digits, from 012 to 789. Put comma-space between triples. "
    "The output starts with 012, 013, 014 and ends with 689, 789, with no separator after 789.",
    "void @(void)", "@();", [((), ", ".join(map("".join, combinations(digits, 3))))],
    """
    char a;
    char b;
    char c;

    a = '0' - 1;
    while (++a <= '7')
    {
        b = a;
        while (++b <= '8')
        {
            c = b;
            while (++c <= '9')
            {
                write(1, &a, 1);
                write(1, &b, 1);
                write(1, &c, 1);
                if (a != '7')
                    write(1, ", ", 2);
            }
        }
    }
    """, **write)

lista.f("ft_print_comb2", "medium", "write whiles",
    "Exiba todos os pares a b de 00 a 99 nos quais a < b. Use dois dígitos para cada valor, espaço dentro do par e vírgula seguida de espaço entre pares. Ordene por a e depois b.",
    "Print every pair a b from 00 through 99 with a < b. Use two digits per value, one space within a pair, and comma-space between pairs. Sort by a and then b.",
    "void @(void)", "@();", [((), ", ".join(f"{a:02d} {b:02d}" for a, b in combinations(range(100), 2)))],
    """
    int a;
    int b;

    a = 0;
    while (a < 99)
    {
        b = a + 1;
        while (b < 100)
        {
            print_two_digits(a);
            write(1, " ", 1);
            print_two_digits(b);
            if (a != 98 || b != 99)
                write(1, ", ", 2);
            b++;
        }
        a++;
    }
    """, auxiliares="""
    static void print_two_digits(int number)
    {
        char tens;
        char units;

        tens = '0' + number / 10;
        units = '0' + number % 10;
        write(1, &tens, 1);
        write(1, &units, 1);
    }
    """, **write)

lista.f("ft_putnbr", "medium", "write whiles para-caracteres classicas",
    "Escreva nb em decimal, com sinal apenas para negativos. Cubra todo o intervalo de int, incluindo zero. Termine no último dígito.",
    "Write nb in decimal with a sign only for negative values. Handle the full int range, including zero. Stop at the last digit.",
    "void @(int nb)", "@(atoi(argv[1]));",
    [((str(n),), str(n)) for n in (42, -12, 0, 1005, -2147483648, 2147483647)],
    """
    long long number;
    long long divisor;
    char digit;

    number = nb;
    if (number < 0)
    {
        write(1, "-", 1);
        number = -number;
    }
    divisor = 1;
    while (number / divisor >= 10)
        divisor *= 10;
    while (divisor > 0)
    {
        digit = '0' + (number / divisor) % 10;
        write(1, &digit, 1);
        divisor /= 10;
    }
    """, **write)

lista.f("ft_print_combn", "hard", "write whiles caracteres",
    "Para 1 ≤ n ≤ 9, escreva todas as combinações de n dígitos em ordem estritamente crescente. "
    "Ordene as combinações e separe-as com vírgula e espaço. Com n = 2, a primeira é 01 e a última é 89.",
    "For 1 ≤ n ≤ 9, print all combinations of n strictly increasing digits. "
    "Output the combinations in order with comma-space between them. For n = 2, start at 01 and end at 89.",
    "void @(int n)", "@(atoi(argv[1]));",
    [((str(n),), ", ".join(map("".join, combinations(digits, n)))) for n in (1, 2, 4, 9)],
    """
    char digits[9];
    int i;

    i = 0;
    while (i < n)
    {
        digits[i] = '0' + i;
        i++;
    }
    write(1, digits, n);
    while (next_group(digits, n))
    {
        write(1, ", ", 2);
        write(1, digits, n);
    }
    """, auxiliares="""
    static int next_group(char *digits, int n)
    {
        int i;

        i = n - 1;
        while (i >= 0 && digits[i] == '9' - (n - 1 - i))
            i--;
        if (i < 0)
            return 0;
        digits[i]++;
        i++;
        while (i < n)
        {
            digits[i] = digits[i - 1] + 1;
            i++;
        }
        return 1;
    }
    """, **write)
