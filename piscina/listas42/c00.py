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
    lista.f(nome, "easy", "write whiles caracteres",
        pt + " Use uma linha contínua sem quebra.", en + " Use a continuous line without a newline.",
        "void @(void)", "@();", [((), chars)], f'write(1, "{chars}", {len(chars)});', **write)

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

COMBINACOES = """
static void combine(char *out, int size, int index, int next)
{
    if (index == size)
    {
        write(1, out, size);
        if (out[0] != '0' + 10 - size)
            write(1, ", ", 2);
        return;
    }
    while (next <= 10 - size + index)
    {
        out[index] = '0' + next;
        combine(out, size, index + 1, next + 1);
        next++;
    }
}
"""

lista.f("ft_print_comb", "medium", "write whiles",
    "Mostre todas as trincas de dígitos estritamente crescentes, de 012 a 789. Separe as trincas com vírgula e espaço.",
    "Print every strictly increasing triple of digits, from 012 to 789. Put comma-space between triples.",
    "void @(void)", "@();", [((), ", ".join(map("".join, combinations(digits, 3))))],
    "char group[3];\n\ncombine(group, 3, 0, 0);", auxiliares=COMBINACOES, **write)

lista.f("ft_print_comb2", "medium", "write whiles",
    "Exiba todos os pares a b de 00 a 99 nos quais a < b. Use dois dígitos para cada valor, espaço dentro do par e vírgula seguida de espaço entre pares. Ordene por a e depois b.",
    "Print every pair a b from 00 through 99 with a < b. Use two digits per value, one space within a pair, and comma-space between pairs. Sort by a and then b.",
    "void @(void)", "@();", [((), ", ".join(f"{a:02d} {b:02d}" for a, b in combinations(range(100), 2)))],
    """
    int a = 0;
    while (a < 99)
    {
        int b = a + 1;
        while (b < 100)
        {
            char pair[] = {'0' + a / 10, '0' + a % 10, ' ', '0' + b / 10, '0' + b % 10};
            write(1, pair, sizeof(pair));
            if (a != 98 || b != 99)
                write(1, ", ", 2);
            b++;
        }
        a++;
    }
    """, **write)

lista.f("ft_putnbr", "medium", "write recursao para-caracteres classicas",
    "Escreva nb em decimal, com sinal apenas para negativos. Cubra todo o intervalo de int, incluindo zero. Termine no último dígito.",
    "Write nb in decimal with a sign only for negative values. Handle the full int range, including zero. Stop at the last digit.",
    "void @(int nb)", "@(atoi(argv[1]));",
    [((str(n),), str(n)) for n in (42, -12, 0, -2147483648, 2147483647)],
    """
    unsigned int magnitude = (unsigned int)nb;
    if (nb < 0)
    {
        write(1, "-", 1);
        magnitude = 0u - magnitude;
    }
    print_unsigned(magnitude);
    """, auxiliares="""
    static void print_unsigned(unsigned int n)
    {
        char digit = '0' + n % 10;
        if (n >= 10)
            print_unsigned(n / 10);
        write(1, &digit, 1);
    }
    """, **write)

lista.f("ft_print_combn", "hard", "write recursao caracteres",
    "Para 1 ≤ n ≤ 9, escreva todas as combinações de n dígitos em ordem estritamente crescente. Ordene as combinações e separe-as com vírgula e espaço.",
    "For 1 ≤ n ≤ 9, print all combinations of n strictly increasing digits. Output the combinations in order with comma-space between them.",
    "void @(int n)", "@(atoi(argv[1]));",
    [((str(n),), ", ".join(map("".join, combinations(digits, n)))) for n in (1, 2, 4, 9)],
    "char group[9];\n\ncombine(group, n, 0, 0);", auxiliares=COMBINACOES, **write)
