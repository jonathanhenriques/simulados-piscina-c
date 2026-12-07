from dataclasses import replace

from ..banco import caso
from .base import Lista42

lista = Lista42("C06")
SAIDA = r"""
static void print_line(const char *str)
{
    int i;

    i = 0;
    while (str[i] != '\0')
    {
        write(1, &str[i], 1);
        i++;
    }
    write(1, "\n", 1);
}
"""

lista.p("ft_print_program_name", "easy", "argc argv write",
    "Escreva o nome do programa como foi recebido em argv[0], seguido por uma quebra de linha.",
    "Write the program invocation name as supplied in argv[0], followed by a newline.",
    [((), "./ft_print_program_name\n"), (("other",), "./ft_print_program_name\n")],
    "#include <unistd.h>\n" + SAIDA + "\nint main(int argc, char **argv)\n{\n    (void)argc;\n    print_line(argv[0]);\n    return 0;\n}")
nome = lista.exercicios["ft_print_program_name"]
lista.exercicios[nome.nome] = replace(
    nome, argv0="./ft_print_program_name",
    casos=(*nome.casos, replace(caso((), "./otro-nombre\n"), argv0="./otro-nombre")),
)

for nome, pt, en, corpo, extras in (
    ("ft_print_params", "Escreva os argumentos em ordem de entrada.", "Print the arguments in their original order.",
     "int i;\n\n    i = 1;\n    while (i < argc)\n    {\n        print_line(argv[i]);\n        i++;\n    }", ""),
    ("ft_rev_params", "Escreva os argumentos do último ao primeiro.", "Print the arguments from last to first.",
     "int i;\n\n    i = argc - 1;\n    while (i > 0)\n    {\n        print_line(argv[i]);\n        i--;\n    }", ""),
    ("ft_sort_params", "Escreva os argumentos em ordem ASCII crescente.", "Print the arguments in ascending ASCII order.",
     "int i = 1;\n    sort_args(argc, argv);\n    while (i < argc)\n        print_line(argv[i++]);", """
static int compare(const char *a, const char *b)
{
    while (*a && *a == *b)
    {
        a++;
        b++;
    }
    return (unsigned char)*a - (unsigned char)*b;
}

static void sort_args(int argc, char **argv)
{
    int i = 2;
    while (i < argc)
    {
        char *value = argv[i];
        int pos = i;
        while (pos > 1 && compare(argv[pos - 1], value) > 0)
        {
            argv[pos] = argv[pos - 1];
            pos--;
        }
        argv[pos] = value;
        i++;
    }
}
"""),
):
    argumentos = ("rio", "", "A", "ab", "A")
    esperado = argumentos
    nivel, assuntos = "easy", "argc argv write"
    if nome == "ft_rev_params":
        esperado = argumentos[::-1]
    if nome == "ft_sort_params":
        esperado = sorted(argumentos)
        nivel, assuntos = "medium", assuntos + " ordenacao"
    lista.p(nome, nivel, assuntos,
        pt + " Use uma linha por argumento e ignore argv[0].",
        en + " Use one line per argument and omit argv[0].",
        [(argumentos, "\n".join(esperado) + "\n"), (("a",), "a\n"), ((), "")],
        "#include <unistd.h>\n" + SAIDA + extras + f"\nint main(int argc, char **argv)\n{{\n    {corpo}\n    return 0;\n}}")
