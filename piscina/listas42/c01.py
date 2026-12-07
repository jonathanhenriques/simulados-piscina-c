from .base import Lista42

lista = Lista42("C01")

for nome, depth, assunto in (("ft_ft", 1, "ponteiros-1"), ("ft_ultimate_ft", 9, "ponteiros-2")):
    chain = "\n".join(f'int {"*" * i}p{i} = &{("n" if i == 1 else f"p{i-1}")};' for i in range(1, depth + 1))
    lista.f(nome, "easy", assunto,
        f"Grave 42 no inteiro alcançado após {depth} desreferências de nbr.",
        f"Follow nbr through {depth} pointer dereferences and store 42 in the final integer.",
        f'void @({"int " + "*" * depth}nbr)',
        f'int n = atoi(argv[1]);\n{chain}\n@(p{depth}); printf("%d", n);',
        [(("1",), "42"), (("-8",), "42")], f'{"*" * depth}nbr = 42;')

lista.f("ft_swap", "easy", "ponteiros-1 classicas",
    "Troque os valores dos inteiros apontados por a e b.", "Exchange the integers addressed by a and b.",
    "void @(int *a, int *b)",
    'int a = atoi(argv[1]), b = atoi(argv[2]); @(&a, &b); printf("%d %d", a, b);',
    [(("4", "-9"), "-9 4"), (("7", "7"), "7 7")],
    "int tmp = *a;\n*a = *b;\n*b = tmp;")

for nome, direto in (("ft_div_mod", True), ("ft_ultimate_div_mod", False)):
    assinatura = "void @(int a, int b, int *div, int *mod)" if direto else "void @(int *a, int *b)"
    pt = "Grave o quociente de a dividido por b em div e o resto em mod."
    en = "Store the quotient of a divided by b in div and the remainder in mod."
    driver = 'int a = atoi(argv[1]), b = atoi(argv[2]); int q, r; @(a, b, &q, &r); printf("%d %d", q, r);'
    corpo = "*div = a / b;\n*mod = a % b;"
    if not direto:
        pt = "Divida o valor em a pelo valor em b. Substitua os valores originais pelo quociente em a e pelo resto em b."
        en = "Divide the value in a by the value in b. Overwrite the originals with the quotient in a and the remainder in b."
        driver = 'int a = atoi(argv[1]), b = atoi(argv[2]); @(&a, &b); printf("%d %d", a, b);'
        corpo = "int dividend = *a;\n*a = dividend / *b;\n*b = dividend % *b;"
    lista.f(nome, "easy", "ponteiros-2", pt, en, assinatura, driver,
        [(("17", "5"), "3 2"), (("-17", "5"), "-3 -2"), (("17", "-5"), "-3 2"), (("0", "3"), "0 0")], corpo)

lista.f("ft_putstr", "easy", "write strings classicas",
    "Exiba os caracteres de str até o terminador, sem incluir o terminador ou acrescentar uma quebra.",
    "Write the characters before the terminator of str, with no added newline.",
    "void @(char *str)", "@(argv[1]);", [(("lua cheia",), "lua cheia"), (("",), ""), (("a\nb",), "a\nb")],
    r"""
    int i;

    i = 0;
    while (str[i] != '\0')
    {
        write(1, &str[i], 1);
        i++;
    }
    """, permitidas=("write",), includes="<unistd.h>")

lista.f("ft_strlen", "easy", "strings whiles classicas",
    "Retorne a quantidade de bytes em str antes do terminador nulo.",
    "Return the number of bytes in str before its null terminator.",
    "int @(char *str)", 'printf("%d", @(argv[1]));', [(("42",), "2"), (("",), "0"), (("um dois",), "7")],
    "int len = 0;\nwhile (str[len])\n    len++;\nreturn len;")

ARRAY = """
int tab[64];
for (int i = 1; i < argc; i++) tab[i - 1] = atoi(argv[i]);
@(tab, argc - 1);
for (int i = 0; i < argc - 1; i++) printf(i ? " %d" : "%d", tab[i]);
"""
lista.f("ft_rev_int_tab", "medium", "vetores ponteiros",
    "Inverta no próprio vetor tab os primeiros size inteiros.",
    "Reverse the first size integers in tab in place.",
    "void @(int *tab, int size)", ARRAY,
    [(("1", "5", "-3"), "-3 5 1"), (("5", "7"), "7 5"), (("2",), "2"), ((), "")],
    """
    int i = 0;
    while (i < size / 2)
    {
        int saved = tab[i];
        tab[i] = tab[size - i - 1];
        tab[size - i - 1] = saved;
        i++;
    }
    """)
lista.f("ft_sort_int_tab", "medium", "vetores ordenacao",
    "Ordene os primeiros size inteiros de tab em ordem crescente, no mesmo vetor. Por exemplo, [3, 1, 2] vira [1, 2, 3].",
    "Sort the first size integers of tab into ascending order in place. For example, [3, 1, 2] becomes [1, 2, 3].",
    "void @(int *tab, int size)", ARRAY,
    [(("1", "5", "-3", "5"), "-3 1 5 5"), (("5", "7"), "5 7"), (("2",), "2"), ((), "")],
    """
    int limit;
    int i;
    int saved;

    limit = size;
    while (limit > 1)
    {
        i = 0;
        while (i + 1 < limit)
        {
            if (tab[i] > tab[i + 1])
            {
                saved = tab[i];
                tab[i] = tab[i + 1];
                tab[i + 1] = saved;
            }
            i++;
        }
        limit--;
    }
    """)
