from string import ascii_lowercase

from .base import Prova, PRINT_NUMBER, programa

prova = Prova("Exam")


for char in "a":
    prova.p("aff_" + char, "easy", "argumentos strings",
        f"Com um argumento, procure '{char}' e escreva-o uma vez se ele aparecer. Com outra quantidade de argumentos, escreva '{char}'. Termine com newline.",
        f"With one argument, print '{char}' once if found. With any other argument count, print '{char}'. End with a newline.",
        [((f"x{char}{char}",), char + "\n"), (("BC",), "\n"), ((), char + "\n"), (("a","b"), char + "\n")],
        programa(f"""
    int i = 0;
    if (argc != 2)
        write(1, "{char}", 1);
    else
    {{
        while (argv[1][i] && argv[1][i] != '{char}')
            i++;
        if (argv[1][i] == '{char}')
            write(1, &argv[1][i], 1);
    }}
    write(1, "\\n", 1);
    return 0;
    """))
    prova.p("only_" + char, "easy", "lacos",
        f"Escreva apenas '{char}' na saída padrão.", f"Write only the character '{char}' to standard output.",
        [((), char), (("abc",), char)], f'#include <unistd.h>\n\nint main(void)\n{{\n    write(1, "{char}", 1);\n    return 0;\n}}')

prova.p("hello", "easy", "lacos",
        "Escreva Hello World! com uma quebra de linha.", "Print Hello World! followed by a newline.",
        [((), "Hello World!\n"), (("other",), "Hello World!\n")],
        r'''
        #include <unistd.h>

        int main(void)
        {
            write(1, "Hello World!\n", 13);
            return 0;
        }
        ''')

for reverse in (False, True):
    name = "maff_revalpha" if reverse else "maff_alpha"
    letters = ascii_lowercase[::-1] if reverse else ascii_lowercase
    result = "".join(c.upper() if i % 2 else c for i, c in enumerate(letters))
    start, end, compare, step = ("z","a",">=","--") if reverse else ("a","z","<=","++")
    prova.p(name, "easy", "lacos",
        f"Mostre o alfabeto de '{start}' até '{end}', alternando minúscula e maiúscula desde a primeira letra. Termine com newline.",
        f"Print the alphabet from '{start}' to '{end}', alternating lower and upper case, starting lowercase. End with a newline.",
        [((), result + "\n"), (("arg",), result + "\n")], f'''
        #include <unistd.h>

        int main(void)
        {{
            char letter = '{start}';
            char output;
            int position = 0;

            while (letter {compare} '{end}')
            {{
                output = letter;
                if (position % 2 == 1)
                    output = letter - 'a' + 'A';
                write(1, &output, 1);
                letter{step};
                position++;
            }}
            write(1, "\\n", 1);
            return 0;
        }}
        ''')

prova.p("fizzbuzz", "easy", "lacos",
        "Mostre de 1 a 100, um valor por linha. Substitua múltiplos de 3 por fizz, de 5 por buzz e dos dois por fizzbuzz.",
        "Print 1 through 100, one entry per line. Replace multiples of 3 with fizz, 5 with buzz, and both with fizzbuzz.",
        [((), "\n".join("fizzbuzz" if i%15==0 else "fizz" if i%3==0 else "buzz" if i%5==0 else str(i)
                        for i in range(1,101)) + "\n")],
        '#include <unistd.h>\n' + PRINT_NUMBER + r'''
        int main(void)
        {
            int i = 1;

            while (i <= 100)
            {
                if (i % 15 == 0)
                    write(1, "fizzbuzz", 8);
                else if (i % 3 == 0)
                    write(1, "fizz", 4);
                else if (i % 5 == 0)
                    write(1, "buzz", 4);
                else
                    print_number(i, 10);
                write(1, "\n", 1);
                i++;
            }
            return 0;
        }
        ''')

prova.p("rev_print", "easy", "strings argumentos",
        "Escreva o único argumento byte a byte de trás para frente. Termine sempre com newline.",
        "Write the single argument byte by byte in reverse. Always end with a newline.",
        [(("lua",), "aul\n"), (("ab c",), "c ba\n"), ((), "\n"), (("a","b"), "\n")],
        programa(r'''
    int size = 0;
    if (argc == 2)
    {
        while (argv[1][size])
            size++;
        while (size > 0)
        {
            size--;
            write(1, &argv[1][size], 1);
        }
    }
    write(1, "\n", 1);
    return 0;'''))

for name, pt, en, lower, upper, expected in (
    ("rotone", "avance uma posição", "shift by one", "'a' + (c - 'a' + 1) % 26", "'A' + (c - 'A' + 1) % 26", "Ba A!"),
    ("rot_13", "avance 13 posições", "shift by 13", "'a' + (c - 'a' + 13) % 26", "'A' + (c - 'A' + 13) % 26", "Nm M!"),
    ("ulstr", "troque maiúsculas e minúsculas", "swap upper and lower case", "'A' + c - 'a'", "'a' + c - 'A'", "aZ z!"),
    ("alpha_mirror", "espelhe cada letra no alfabeto preservando sua caixa", "mirror each letter within its own case", "'z' - (c - 'a')", "'Z' - (c - 'A')", "Za A!"),
):
    prova.p(name, "easy", "strings argumentos",
        f"Com um argumento, {pt}. Preserve bytes não alfabéticos e termine com newline. Com outra quantidade, escreva apenas newline.",
        f"With one argument, {en}. Preserve nonletters and end with a newline. With any other argument count, write only a newline.",
        [(("Az Z!",), expected + "\n"), (("12",), "12\n"), ((), "\n"), (("a","b"), "\n")],
        programa(f'''
    int i = 0;
    char c;

    if (argc == 2)
    {{
        while (argv[1][i])
        {{
            c = argv[1][i];
            if (c >= 'a' && c <= 'z')
                c = {lower};
            else if (c >= 'A' && c <= 'Z')
                c = {upper};
            write(1, &c, 1);
            i++;
        }}
    }}
    write(1, "\\n", 1);
    return 0;'''))

prova.p("search_and_replace", "easy", "strings argumentos",
        "Com texto, caractere de busca e caractere substituto, escreva o texto após trocar todas as ocorrências. Com argumentos inválidos, escreva só newline. Termine com newline.",
        "Given a text, a search character and a replacement, print the text with every match replaced. With invalid arguments, print only a newline. End with a newline.",
        [(("banana","a","o"), "bonono\n"), (("zaz","r","u"), "zaz\n"), (("zaz","aa","u"), "\n"), ((), "\n")],
        programa(r'''
    int i = 0;
    char c;

    if (argc == 4 && argv[2][0] && !argv[2][1] && argv[3][0] && !argv[3][1])
    {
        while (argv[1][i])
        {
            c = argv[1][i];
            if (c == argv[2][0])
                c = argv[3][0];
            write(1, &c, 1);
            i++;
        }
    }
    write(1, "\n", 1);
    return 0;'''), permitidas=("write","exit"))

prova.p("aff_z", "easy", "argumentos strings",
        "Escreva z e newline, inclusive se não houver z no argumento ou se a quantidade de argumentos for diferente de um.",
        "Print z and a newline, including when the argument has no z or the argument count is not one.",
        [(("abc",), "z\n"), (("zaz",), "z\n"), ((), "z\n")],
        r'''#include <unistd.h>

int main(void)
{
    write(1, "z\n", 2);
    return 0;
}
''')
prova.p("only_z", "easy", "lacos", "Escreva somente z.", "Print only z.",
        [((), "z"), (("abc",), "z")], r'''#include <unistd.h>

int main(void)
{
    write(1, "z", 1);
    return 0;
}
''')
