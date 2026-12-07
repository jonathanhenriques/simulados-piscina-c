from .base import Lista42

lista = Lista42("C04")
for nome in ("ft_strlen", "ft_putstr", "ft_putnbr"):
    lista.repetido(nome)

BASE_SIZE = """
unsigned int base_size(const char *base, int reject_space)
{
    unsigned int size = 0;
    while (base[size])
    {
        unsigned int i = 0;
        char c = base[size];
        if (c == '+' || c == '-' || (reject_space && (c == ' ' || (c >= '\\t' && c <= '\\r'))))
            return 0;
        while (i < size)
        {
            if (base[i++] == c)
                return 0;
        }
        size++;
    }
    if (size < 2)
        return 0;
    return size;
}
"""
PARSE = """
int parse_base(const char *str, const char *base, unsigned int size)
{
    unsigned int value = 0;
    int negative = 0;
    while (*str == ' ' || (*str >= '\\t' && *str <= '\\r'))
        str++;
    while (*str == '+' || *str == '-')
    {
        if (*str == '-')
            negative = !negative;
        str++;
    }
    while (*str)
    {
        unsigned int index = 0;
        while (index < size && base[index] != *str)
            index++;
        if (index == size)
            break;
        value = value * size + index;
        str++;
    }
    if (negative)
        value = 0u - value;
    return (int)value;
}
"""

SIGNS_PT = "Pule os espaços em branco iniciais, depois todos os sinais consecutivos. Uma quantidade ímpar de sinais - torna o valor negativo. Leia os dígitos até o primeiro byte inválido."
SIGNS_EN = "Skip leading whitespace and then consume consecutive signs. An odd number of minus signs makes the value negative. Read digits up to the first invalid byte."

lista.f("ft_atoi", "medium", "strings classicas para-numeros",
    "Converta o prefixo de str para inteiro decimal. " + SIGNS_PT,
    "Convert the prefix of str to a decimal integer. " + SIGNS_EN,
    "int @(char *str)", 'printf("%d", @(argv[1]));',
    [((" \t---+42kg",), "-42"), (("--+05!",), "5"), (("+ 2",), "0"), (("",), "0"), (("-2147483648",), "-2147483648")],
    'return parse_base(str, "0123456789", 10);', auxiliares="static " + PARSE.lstrip())

lista.f("ft_putnbr_base", "hard", "write para-caracteres recursao",
    "Exiba nbr usando os símbolos de base como dígitos, do zero em diante. Anteponha - para negativos. Uma base com menos de dois símbolos, repetição ou sinal + ou - produz saída vazia.",
    "Print nbr with base supplying its digit symbols in order from zero. Prefix negatives with a minus sign. A base with fewer than two symbols, repeated symbols, or a plus or minus sign produces no output.",
    "void @(int nbr, char *base)", "@(atoi(argv[1]), argv[2]);",
    [(("42", "0123456789ABCDEF"), "2A"), (("-4", "01"), "-100"), (("0", "ab"), "a"),
     (("7", "ab+a"), ""), (("1", "a"), ""), (("2", "a "), " a"), (("-2147483648", "0123456789"), "-2147483648")],
    """
    unsigned int size = base_size(base, 0);
    unsigned int magnitude = (unsigned int)nbr;
    if (!size)
        return;
    if (nbr < 0)
    {
        write(1, "-", 1);
        magnitude = 0u - magnitude;
    }
    print_base(magnitude, base, size);
    """, auxiliares="static " + BASE_SIZE.lstrip() + """
    static void print_base(unsigned int n, const char *base, unsigned int size)
    {
        if (n >= size)
            print_base(n / size, base, size);
        write(1, base + n % size, 1);
    }
    """, includes="<unistd.h>", permitidas=("write",))

lista.f("ft_atoi_base", "hard", "strings para-numeros classicas",
    "Leia str usando os símbolos em base como dígitos. " + SIGNS_PT + " Retorne zero para base inválida: menos de dois símbolos, repetição, sinal ou espaço em branco.",
    "Read str with the symbols in base as digits. " + SIGNS_EN + " Return zero for an invalid base: fewer than two symbols, duplicates, signs, or whitespace.",
    "int @(char *str, char *base)", 'printf("%d", @(argv[1], argv[2]));',
    [((" \t---+101X", "01"), "-5"), (("2A!", "0123456789ABCDEF"), "42"),
     (("--yx", "xy"), "2"), (("1", "01 "), "0"), (("1", "010"), "0"), (("1", ""), "0")],
    "unsigned int size = base_size(base, 1);\nif (!size)\n    return 0;\nreturn parse_base(str, base, size);",
    auxiliares="static " + BASE_SIZE.lstrip() + "\nstatic " + PARSE.lstrip())
