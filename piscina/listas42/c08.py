from .base import Lista42

lista = Lista42("C08")

H_FT = """#ifndef FT_H
#define FT_H
void ft_putchar(char c);
void ft_swap(int *a, int *b);
void ft_putstr(char *str);
int ft_strlen(char *str);
int ft_strcmp(char *s1, char *s2);
#endif
"""
lista.h("ft.h", "easy",
    "Crie o cabeçalho ft.h com as declarações de ft_putchar, ft_swap, ft_putstr, ft_strlen e ft_strcmp. Proteja contra inclusão repetida.",
    "Create ft.h declaring ft_putchar, ft_swap, ft_putstr, ft_strlen and ft_strcmp, with an include guard. Use the signatures from C00, C01 and C03.",
    """
    #include "ft.h"
    #include "ft.h"
    #include <stdio.h>
    int main(void)
    {
        _Static_assert(_Generic(&ft_putchar, void (*)(char): 1, default: 0), "ft_putchar");
        _Static_assert(_Generic(&ft_swap, void (*)(int *, int *): 1, default: 0), "ft_swap");
        _Static_assert(_Generic(&ft_putstr, void (*)(char *): 1, default: 0), "ft_putstr");
        _Static_assert(_Generic(&ft_strlen, int (*)(char *): 1, default: 0), "ft_strlen");
        _Static_assert(_Generic(&ft_strcmp, int (*)(char *, char *): 1, default: 0), "ft_strcmp");
        puts("OK");
    }
    """, [((), "OK\n")], H_FT)
lista.h("ft_boolean.h", "medium",
    "Defina t_bool, TRUE, FALSE, EVEN(nbr), EVEN_MSG, ODD_MSG e SUCCESS. EVEN distingue inteiros pares e ímpares. As mensagens em inglês terminam com quebra de linha e SUCCESS permite retornar sucesso de main.",
    "Provide t_bool, TRUE, FALSE, EVEN(nbr), EVEN_MSG, ODD_MSG and SUCCESS. EVEN tests integer parity. The English messages end in a newline and SUCCESS is the successful main return code.",
    """
    #include "ft_boolean.h"
    #include <stdio.h>
    int main(int argc, char **argv)
    {
        (void)argv;
        t_bool value = FALSE;
        if (EVEN(argc - 1)) value = TRUE;
        if (value == TRUE) fputs(EVEN_MSG, stdout);
        else fputs(ODD_MSG, stdout);
        return SUCCESS;
    }
    """,
    [((), "I have an even number of arguments.\n"), (("x",), "I have an odd number of arguments.\n"),
     (("x", "y"), "I have an even number of arguments.\n")],
    r"""
    #ifndef FT_BOOLEAN_H
    #define FT_BOOLEAN_H
    #include <unistd.h>
    typedef enum e_bool { FALSE, TRUE } t_bool;
    #define EVEN(nbr) (((nbr) % 2) == 0)
    #define EVEN_MSG "I have an even number of arguments.\n"
    #define ODD_MSG "I have an odd number of arguments.\n"
    #define SUCCESS 0
    #endif
    """)
lista.h("ft_abs.h", "medium",
    "Defina a macro ABS(Value) para obter o valor absoluto. A macro também deve funcionar com expressões.",
    "Define the function-like macro ABS(Value) to produce an absolute value, including when passed an expression.",
    """
    #include "ft_abs.h"
    #include <stdio.h>
    #include <stdlib.h>
    int main(int argc, char **argv)
    {
        (void)argc;
        int n = atoi(argv[1]);
        printf("%d", ABS(n - 2) * 3);
    }
    """, [(("4",), "6"), (("-2",), "12"), (("2",), "0")],
    """
    #ifndef FT_ABS_H
    #define FT_ABS_H
    #define ABS(Value) ((Value) * (1 - 2 * ((Value) < 0)))
    #endif
    """)
lista.h("ft_point.h", "easy",
    "Declare t_point em ft_point.h. A estrutura contém os campos int x e int y.",
    "Declare t_point in ft_point.h with int members x and y.",
    """
    #include "ft_point.h"
    #include <stdio.h>
    int main(void)
    {
        t_point point;
        point.x = 42;
        point.y = 21;
        printf("%d %d", point.x, point.y);
    }
    """, [((), "42 21")],
    """
    #ifndef FT_POINT_H
    #define FT_POINT_H
    typedef struct s_point { int x; int y; } t_point;
    #endif
    """)
STOCK = ("ft_stock_str.h", """#ifndef FT_STOCK_STR_H
#define FT_STOCK_STR_H
typedef struct s_stock_str {
    int size;
    char *str;
    char *copy;
} t_stock_str;
#endif
""")
lista.f("ft_strs_to_tab", "hard", "malloc vetores estruturas",
    "Aloque um vetor de registros para os ac textos de av, na ordem original. Cada registro contém o tamanho, o endereço original e uma cópia alocada. O último registro tem str igual a NULL. Retorne NULL em caso de erro. O teste mostra cada registro como tamanho:cópia, seguido de |.",
    "Allocate records for the ac strings in av in their original order. Each stores the length, original address and allocated copy. Terminate the array with a record whose str is NULL. Return NULL on error. The grader shows each record as length:copy followed by |.",
    "struct s_stock_str *@(int ac, char **av)",
    """
    t_stock_str *r = @(argc - 1, argv + 1);
    if (!r) return 1;
    for (int i = 0; i < argc - 1; i++) {
        if (r[i].str != argv[i + 1] || r[i].copy == r[i].str || !r[i].copy) return 1;
        printf("%d:%s|", r[i].size, r[i].copy);
        free(r[i].copy);
    }
    if (r[argc - 1].str) return 1;
    free(r);
    """,
    [(("Rio", "", "lua cheia"), "3:Rio|0:|9:lua cheia|"), (("a",), "1:a|"), ((), "")],
    """
    t_stock_str *out = malloc((ac + 1) * sizeof(*out));
    int i = 0;
    if (!out)
        return NULL;
    while (i < ac)
    {
        int len = 0;
        while (av[i][len])
            len++;
        char *copy = malloc((size_t)len + 1);
        if (!copy)
        {
            while (i)
                free(out[--i].copy);
            free(out);
            return NULL;
        }
        int j = 0;
        while (j <= len)
        {
            copy[j] = av[i][j];
            j++;
        }
        out[i].size = len;
        out[i].str = av[i];
        out[i].copy = copy;
        i++;
    }
    out[i].size = 0;
    out[i].str = NULL;
    out[i].copy = NULL;
    return out;
    """, anexo=STOCK, includes="<stdlib.h>", permitidas=("malloc", "free"))
lista.f("ft_show_tab", "medium", "write vetores estruturas",
    "Percorra os registros até str ser NULL. Para cada registro, escreva str, size em decimal e copy, cada valor em sua própria linha.",
    "Walk the records until str is NULL. For each record, print str, decimal size and copy, one value per line.",
    "void @(struct s_stock_str *par)",
    """
    t_stock_str tab[32];
    for (int i = 1; i < argc; i += 3)
        tab[(i-1)/3] = (t_stock_str){atoi(argv[i + 1]), argv[i], argv[i + 2]};
    tab[(argc-1)/3] = (t_stock_str){0, NULL, NULL};
    @(tab);
    """,
    [(("Rio", "3", "Rio", "", "0", ""), "Rio\n3\nRio\n\n0\n\n"),
     (("agua", "4", "copia"), "agua\n4\ncopia\n"), ((), "")],
    r"""
    while (par->str)
    {
        print_line(par->str);
        print_number(par->size);
        write(1, "\n", 1);
        print_line(par->copy);
        par++;
    }
    """, auxiliares=r"""
    static void print_line(const char *s)
    {
        while (*s)
            write(1, s++, 1);
        write(1, "\n", 1);
    }

    static void print_number(unsigned int n)
    {
        char digit = '0' + n % 10;
        if (n >= 10)
            print_number(n / 10);
        write(1, &digit, 1);
    }
    """, anexo=STOCK, includes="<unistd.h>", permitidas=("write",))
