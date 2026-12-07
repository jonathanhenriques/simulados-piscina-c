from .base import Lista42

lista = Lista42("C05")

def inteiro(nome, nivel, assunto, pt, en, parametros, valores, corpo, *, auxiliares=""):
    assinatura = ", ".join("int " + p for p in parametros.split())
    args = ", ".join(f"atoi(argv[{i}])" for i, _ in enumerate(parametros.split(), 1))
    lista.f(nome, nivel, assunto, pt, en, f"int @({assinatura})", f'printf("%d", @({args}));',
            [(tuple(map(str, dados)), str(esperado)) for dados, esperado in valores], corpo, auxiliares=auxiliares)

for modo, corpo, assunto in (
    ("iterative", "int result = 1;\nif (nb < 0)\n    return 0;\nwhile (nb > 1)\n{\n    result = result * nb;\n    nb--;\n}\nreturn result;", "whiles"),
    ("recursive", "if (nb < 0)\n    return 0;\nif (nb < 2)\n    return 1;\nreturn nb * ft_recursive_factorial(nb - 1);", "recursao"),
):
    pt_modo = "iterativo" if modo == "iterative" else "recursivo"
    inteiro(f"ft_{modo}_factorial", "medium", assunto,
        f"Use um algoritmo {pt_modo} para retornar o fatorial de nb. Para entrada negativa, retorne zero.",
        f"Use an {modo} algorithm to return nb factorial. Return zero for negative input.",
        "nb", [((n,), v) for n, v in ((5, 120), (0, 1), (1, 1), (-2, 0), (12, 479001600))], corpo)

for modo, corpo, assunto in (
    ("iterative", "int result = 1;\nif (power < 0)\n    return 0;\nwhile (power > 0)\n{\n    result = result * nb;\n    power--;\n}\nreturn result;", "whiles"),
    ("recursive", "if (power < 0)\n    return 0;\nif (!power)\n    return 1;\nreturn nb * ft_recursive_power(nb, power - 1);", "recursao"),
):
    pt_modo = "iterativo" if modo == "iterative" else "recursivo"
    inteiro(f"ft_{modo}_power", "medium", assunto,
        f"Use um algoritmo {pt_modo} para elevar nb a power. Retorne zero se power for negativo. Qualquer base elevada a zero produz 1.",
        f"Use an {modo} algorithm to raise nb to power. Return zero for a negative exponent. Every base to the power of zero yields 1.",
        "nb power", [((2, 5), 32), ((-3, 3), -27), ((0, 0), 1), ((9, -1), 0)], corpo)

inteiro("ft_fibonacci", "medium", "recursao",
    "Retorne recursivamente o termo de índice index na série 0, 1, 1, 2, 3, …, de índice inicial zero. Retorne -1 para índice negativo.",
    "Recursively return term index of the sequence 0, 1, 1, 2, 3, …, starting at index zero. Return -1 for a negative index.",
    "index", [((n,), v) for n, v in ((0, 0), (1, 1), (2, 1), (7, 13), (10, 55), (-1, -1))],
    "if (index < 0)\n    return -1;\nif (index < 2)\n    return index;\nreturn ft_fibonacci(index - 1) + ft_fibonacci(index - 2);")
inteiro("ft_sqrt", "medium", "whiles classicas",
    "Retorne a raiz quadrada inteira exata de nb, ou zero se não existir.",
    "Return the exact integer square root of nb, or zero if it does not exist.",
    "nb", [((n,), v) for n, v in ((-1, 0), (0, 0), (1, 1), (25, 5), (26, 0), (2147395600, 46340))],
    """
    long long root = 1;
    while (root * root <= nb)
    {
        if (root * root == nb)
            return root;
        root++;
    }
    return 0;
    """)
PRIME = """
int is_prime(int n)
{
    int divisor = 2;
    if (n < 2)
        return 0;
    while ((long long)divisor * divisor <= n)
    {
        if (n % divisor == 0)
            return 0;
        divisor++;
    }
    return 1;
}
"""
inteiro("ft_is_prime", "medium", "whiles condicoes",
    "Retorne 1 se nb for primo e 0 nos demais casos.",
    "Return 1 if nb is prime and 0 otherwise.",
    "nb", [((n,), v) for n, v in ((2, 1), (4, 0), (1, 0), (-7, 0), (97, 1), (2147483647, 1))],
    "return is_prime(nb);", auxiliares="static " + PRIME.lstrip())
inteiro("ft_find_next_prime", "medium", "whiles condicoes",
    "Retorne o menor primo maior ou igual a nb.",
    "Return the smallest prime greater than or equal to nb.",
    "nb", [((n,), v) for n, v in ((-3, 2), (14, 17), (17, 17), (24, 29), (2147483647, 2147483647))],
    "if (nb < 2)\n    nb = 2;\nwhile (!is_prime(nb))\n    nb++;\nreturn nb;", auxiliares="static " + PRIME.lstrip())

def queens(prefix=()):
    if len(prefix) == 10:
        yield "".join(map(str, prefix))
    else:
        for row in range(10):
            if all(row != old and abs(row - old) != len(prefix) - col for col, old in enumerate(prefix)):
                yield from queens((*prefix, row))

solucoes = tuple(queens())
lista.f("ft_ten_queens_puzzle", "hard", "recursao write vetores",
    "Mostre todas as disposições de 10 rainhas em um tabuleiro 10 × 10, sem compartilhar linha, coluna ou diagonal. Cada linha da saída contém 10 dígitos, as linhas das rainhas nas colunas 0 a 9. Ordene as linhas lexicograficamente e retorne o total.",
    "Print all placements of ten queens on a 10 × 10 board without shared rows, columns, or diagonals. Each output line has ten digits giving the rows in columns 0 through 9. Print lines in lexicographic order and return their count.",
    "int @(void)", 'int n = @(); printf("%d", n);',
    [((), "\n".join((*solucoes, str(len(solucoes)))))],
    "char rows[10];\nreturn place(rows, 0);", includes="<unistd.h>", permitidas=("write",),
    auxiliares="""
    static int safe(const char *rows, int col, char row)
    {
        int i = 0;
        while (i < col)
        {
            int distance = col - i;
            int delta = row - rows[i];
            if (!delta || delta == distance || delta == -distance)
                return 0;
            i++;
        }
        return 1;
    }

    static int place(char *rows, int col)
    {
        int total = 0;
        char row = '0';
        if (col == 10)
        {
            write(1, rows, 10);
            write(1, "\\n", 1);
            return 1;
        }
        while (row <= '9')
        {
            if (safe(rows, col, row))
            {
                rows[col] = row;
                total += place(rows, col + 1);
            }
            row++;
        }
        return total;
    }
    """)

lista.titulos["ft_ten_queens_puzzle"] = "The Ten Queens"
