from .base import Lista
from textwrap import indent

lista = Lista("C06")
programa = lista.programa
topicos = "argc argv write whiles"

programa("show_program_filename", "Exibir o nome do executável", "easy", topicos,
         "Escreva o nome do executável a partir de argv[0]. Se houver um caminho, exiba apenas o trecho após a última barra. Termine com quebra de linha.",
         "Print the executable name from argv[0]. If it contains a path, print only the text after the final slash. End with a newline.",
         [((), "show_program_filename\n"), (("ignorado",), "show_program_filename\n")],
         """
         #include <unistd.h>

         int main(int argc, char **argv)
         {
             const char *name = argv[0];
             const char *p = name;

             (void)argc;
             while (*p)
             {
                 if (*p == '/')
                     name = p + 1;
                 p++;
             }
             write(1, name, p - name);
             write(1, "\\n", 1);
             return 0;
         }
         """)

IMPRIMIR = """
static void print_line(const char *text)
{
    while (*text)
    {
        write(1, text, 1);
        text++;
    }
    write(1, "\\n", 1);
}
"""

for nome, titulo, nivel, extra, pt, en, trecho, exemplos in (
    ("show_arguments", "Mostrar os argumentos recebidos", "easy", "",
     "Exiba os argumentos na ordem em que chegaram.",
     "Print the arguments in their original order.",
     "int i = 1;\n\nwhile (i < argc)\n    print_line(argv[i++]);",
     [(("sol", "lua"), "sol\nlua\n"), (("um dois", "", "tres"), "um dois\n\ntres\n")]),
    ("show_arguments_back", "Mostrar os argumentos de trás para frente", "easy", "",
     "Exiba os argumentos do último ao primeiro.",
     "Print the arguments from last to first.",
     "while (--argc > 0)\n    print_line(argv[argc]);",
     [(("sol", "lua"), "lua\nsol\n"), (("um dois", "", "tres"), "tres\n\num dois\n")]),
    ("show_sorted_arguments", "Mostrar os argumentos em ordem alfabética", "medium", " ordenacao",
     "Exiba os argumentos em ordem crescente pelos bytes ASCII. Preserve os repetidos.",
     "Print the arguments in ascending ASCII byte order. Keep duplicates.",
     """int i = 2;

while (i < argc)
{
    char *arg = argv[i];
    int j = i;

    while (j > 1 && compare(argv[j - 1], arg) > 0)
    {
        argv[j] = argv[j - 1];
        j--;
    }
    argv[j] = arg;
    i++;
}
i = 1;
while (i < argc)
    print_line(argv[i++]);""",
     [(("uva", "abacate", "laranja"), "abacate\nlaranja\nuva\n"), (("a", "Z", "a", ""), "\nZ\na\na\n")]),
):
    comparador = """
static int compare(const char *a, const char *b)
{
    while (*a && *a == *b)
    {
        a++;
        b++;
    }
    return (unsigned char)*a - (unsigned char)*b;
}
""" if extra else ""
    programa(nome, titulo, nivel, topicos + extra,
             pt + " Escreva um argumento por linha, inclusive se estiver vazio. Ignore argv[0]. Sem argumentos, a saída é vazia.",
             en + " Write one argument per line, including empty strings. Skip argv[0]. With no arguments, write nothing.",
             [*exemplos, (("a",), "a\n"), ((), "")],
             "#include <unistd.h>\n" + IMPRIMIR + comparador
             + "\nint main(int argc, char **argv)\n{\n" + indent(trecho, "    ") + "\n    return 0;\n}")


v = lista.variacao
v("show_program_filename", "show_program_invocation", "Mostrar o nome seguido do primeiro argumento",
  "Exiba o nome do executável após a última barra em argv[0]. Se houver um primeiro argumento, acrescente um espaço e esse argumento. Termine com uma quebra de linha.",
  "Print the executable name after the last slash in argv[0]. If a first argument exists, append a space and that argument. End with a newline.",
  [((), "show_program_invocation\n"), (("sol",), "show_program_invocation sol\n"), (("", "lua"), "show_program_invocation \n")],
  mudancas=(("    (void)argc;\n", ""),
           ("    write(1, name, p - name);",
            "    write(1, name, p - name);\n    if (argc > 1)\n    {\n        p = argv[1];\n        write(1, \" \", 1);\n        while (*p)\n            write(1, p++, 1);\n    }")))

v("show_arguments", "show_odd_arguments", "Mostrar os argumentos nas posições ímpares",
  "Exiba argv[1], argv[3], argv[5] e assim por diante. Escreva um argumento por linha. Se nenhum argumento for recebido, a saída é vazia.",
  "Print argv[1], argv[3], argv[5], and so on, one argument per line. With no arguments write nothing.",
  [(("a", "b", "c", "d"), "a\nc\n"), (("a", "", "b"), "a\nb\n"), (("",), "\n"), ((), "")],
  mudancas=(("while (i < argc)\n        print_line(argv[i++]);",
           "while (i < argc)\n    {\n        print_line(argv[i]);\n        i += 2;\n    }"),))

v("show_arguments_back", "show_arguments_back_marked", "Mostrar os argumentos ao contrário com um marcador",
  "Exiba os argumentos do último ao primeiro. Comece cada linha com '> ' seguido do texto do argumento. Ignore argv[0].",
  "Write arguments from last to first, one per line. Start each line with '> ' followed by the argument. Skip argv[0].",
  [(("sol", "lua"), "> lua\n> sol\n"), (("", "a"), "> a\n> \n"), ((), "")],
  mudancas=(("    while (*text)", '    write(1, "> ", 2);\n    while (*text)'),))

v("show_sorted_arguments", "show_arguments_descending", "Ordenar argumentos em ordem decrescente",
  "Exiba os argumentos em ordem decrescente pelos bytes ASCII, um por linha. Preserve os repetidos e ignore o nome do programa.",
  "Write arguments in descending ASCII byte order, one per line. Keep duplicates and skip the program name.",
  [(("uva", "abacate", "laranja"), "uva\nlaranja\nabacate\n"), (("a", "Z", "a", ""), "a\na\nZ\n\n"), ((), "")],
  mudancas=(("compare(argv[j - 1], arg) > 0", "compare(argv[j - 1], arg) < 0"),))
