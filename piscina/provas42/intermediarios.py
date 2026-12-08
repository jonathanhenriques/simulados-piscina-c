from .base import ALLOC, WRITE, NUMBERS, PRINT_NUMBER, Prova, programa

prova = Prova("Exam")

prova.f("print_bits", "medium", "bits",
        "Escreva os oito bits de octet do mais significativo ao menos significativo, sem newline.",
        "Print the eight bits of octet, most significant first, without a newline.",
        "void @(unsigned char octet)", "@((unsigned char)atoi(argv[1]));",
        [(("2",),"00000010"), (("128",),"10000000"), (("255",),"11111111"), (("0",),"00000000")],
        """
        unsigned int place = 128;
        char bit;

        while (place > 0)
        {
            bit = '0' + (octet / place) % 2;
            write(1, &bit, 1);
            place /= 2;
        }
        """, **WRITE)

prova.p("do_op", "medium", "conversao argumentos",
        "Receba inteiro, operador (+, -, *, /, %) e inteiro. Imprima o resultado inteiro e newline, ou só newline se a quantidade de argumentos estiver errada.",
        "Take integer, operator (+, -, *, /, %) and integer. Print the integer result and a newline, or just a newline for a wrong argument count.",
        [(("42","+","21"),"63\n"), (("-9","/","2"),"-4\n"), (("-9","%","2"),"-1\n"),
         (("4","*","-3"),"-12\n"), (("4","-","8"),"-4\n"), ((),"\n")],
        r'''
        #include <stdio.h>
        #include <stdlib.h>

        int main(int argc, char **argv)
        {
            int a;
            int b;
            int result = 0;

            if (argc != 4)
            {
                printf("\n");
                return 0;
            }
            a = atoi(argv[1]);
            b = atoi(argv[3]);
            if (argv[2][0] == '+')
                result = a + b;
            else if (argv[2][0] == '-')
                result = a - b;
            else if (argv[2][0] == '*')
                result = a * b;
            else if (argv[2][0] == '/' && b != 0)
                result = a / b;
            else if (argv[2][0] == '%' && b != 0)
                result = a % b;
            printf("%d\n", result);
            return 0;
        }
        ''', permitidas=("atoi","printf","write"))

prova.f("ft_atoi_base_exam", "medium", "conversao strings",
        "Leia os dígitos da cadeia na base str_base, de 2 a 16, aceitando letras em ambas as caixas. Um sinal - só é reconhecido na primeira posição.",
        "Read the string in base str_base, from 2 to 16, accepting either letter case. A minus sign is recognized only at the start.",
        "int @(const char *str, int str_base)", 'printf("%d",@(argv[1],atoi(argv[2])));',
        [(("12FDB3","16"),"1244595"), (("-11","2"),"-3"), (("0123","4"),"27"), (("0","10"),"0")],
        """
        int sign = 1;
        int digit;
        long long value = 0;

        if (str_base < 2 || str_base > 16)
            return 0;
        if (*str == '-')
        {
            sign = -1;
            str++;
        }
        while (*str)
        {
            digit = digit_value(*str);
            if (digit < 0 || digit >= str_base)
                break;
            value = value * str_base + digit;
            str++;
        }
        return (int)(value * sign);
        """, auxiliares="""
        static int digit_value(char c)
        {
            if (c >= '0' && c <= '9')
                return c - '0';
            if (c >= 'a' && c <= 'f')
                return c - 'a' + 10;
            if (c >= 'A' && c <= 'F')
                return c - 'A' + 10;
            return -1;
        }
        """)

for reverse in (False, True):
    name = "ft_rrange" if reverse else "ft_range_exam"
    a, b = ("end", "start") if reverse else ("start", "end")
    pt = "do fim ao início" if reverse else "do início ao fim"
    en = "from end to start" if reverse else "from start to end"
    prova.f(name,"medium","malloc vetores",
        f"Aloque um vetor de valores consecutivos {pt}, incluindo os dois extremos.",
        f"Allocate an array of consecutive integers {en}, including both endpoints.",
        "int *@(int start, int end)",
        '''int a=atoi(argv[1]), b=atoi(argv[2]), n=abs(a-b)+1;
        int *r=@(a,b);
        if (!r) return 1;
        for (int i=0;i<n;i++) printf("%d ",r[i]);
        free(r);''',
        [(tuple(map(str,(x,y))), "".join(f"{v} " for v in range(t[0],t[1]+(1 if t[0]<=t[1] else -1),1 if t[0]<=t[1] else -1)))
         for x,y in ((1,3),(3,1),(0,0),(-2,1)) for t in ((y,x) if reverse else (x,y),)],
        f"""
        long long length = (long long){b} - {a};
        int step = 1;
        long long i = 0;
        int *values;
        if (length < 0)
        {{
            length = -length;
            step = -1;
        }}
        length++;
        values = malloc((size_t)length * sizeof(*values));
        if (!values)
            return NULL;
        while (i < length)
        {{
            values[i] = {a} + i * step;
            i++;
        }}
        return values;
        """, **ALLOC)

prova.p("hidenp", "medium", "strings argumentos",
        "Com duas cadeias, imprima 1 se a primeira for subsequência da segunda e 0 caso contrário. A cadeia vazia é subsequência. Termine com newline. Sem dois argumentos, escreva só newline.",
        "With two strings, print 1 if the first is a subsequence of the second and 0 otherwise. The empty string matches. End with a newline. With a wrong argument count print only a newline.",
        [(("abc","a-b-c"),"1\n"), (("ab","ba"),"0\n"), (("","x"),"1\n"), (("aa","a"),"0\n"), ((),"\n")],
        programa(r'''
    int i = 0;
    int j = 0;

    if (argc == 3)
    {
        while (argv[1][i] && argv[2][j])
        {
            if (argv[1][i] == argv[2][j])
                i++;
            j++;
        }
        if (!argv[1][i])
            write(1, "1", 1);
        else
            write(1, "0", 1);
    }
    write(1, "\n", 1);
    return 0;'''))

GCD = """
static unsigned int gcd(unsigned int a, unsigned int b)
{
    unsigned int remainder;
    while (b)
    {
        remainder = a % b;
        a = b;
        b = remainder;
    }
    return a;
}
"""
prova.f("lcm", "medium", "conversao",
        "Retorne o mínimo múltiplo comum de a e b. Se algum for zero, retorne 0.",
        "Return the least common multiple of a and b. Return zero if either is zero.",
        "unsigned int @(unsigned int a, unsigned int b)",
        'printf("%u",@(strtoul(argv[1],NULL,10),strtoul(argv[2],NULL,10)));',
        [(("6","8"),"24"), (("10","15"),"30"), (("0","9"),"0"), (("7","7"),"7")],
        "if (!a || !b)\n    return 0;\nreturn (a / gcd(a,b)) * b;", auxiliares=GCD)

prova.p("pgcd", "medium", "conversao argumentos",
        "Escreva o máximo divisor comum entre dois inteiros positivos e newline. Com outra quantidade de argumentos, escreva só newline.",
        "Print the greatest common divisor of two positive integers and a newline. With a wrong argument count print only a newline.",
        [(("24","18"),"6\n"), (("7","13"),"1\n"), (("10","10"),"10\n"), ((),"\n")],
        '#include <stdio.h>\n#include <stdlib.h>\n'+GCD+r'''
        int main(int argc, char **argv)
        {
            if (argc == 3)
                printf("%u", gcd(atoi(argv[1]), atoi(argv[2])));
            printf("\n");
            return 0;
        }
        ''', permitidas=("printf","atoi","malloc","free"))

prova.p("paramsum", "easy", "argumentos conversao",
        "Escreva a quantidade de argumentos depois do nome do programa, seguida de newline.",
        "Print the number of arguments after the program name, followed by a newline.",
        [((),"0\n"), (("one",),"1\n"), (("a","","b"),"3\n"), (("x",)*12,"12\n")],
        programa(r'''
    (void)argv;
    print_number(argc - 1, 10);
    write(1, "\n", 1);
    return 0;''', auxiliares=PRINT_NUMBER))

prova.p("print_hex", "medium", "conversao argumentos",
        "Mostre o inteiro decimal não negativo em hexadecimal minúsculo, seguido de newline. Com outra quantidade de argumentos, escreva só newline.",
        "Print the nonnegative decimal argument in lowercase hexadecimal followed by a newline. With a wrong argument count print only a newline.",
        [(("42",),"2a\n"), (("255",),"ff\n"), (("0",),"0\n"), ((),"\n")],
        programa(r'''
    if (argc == 2)
        print_number(read_number(argv[1]), 16);
    write(1, "\n", 1);
    return 0;''', auxiliares=NUMBERS))

prova.p("tab_mult", "medium", "conversao argumentos",
        "Dado um inteiro positivo n, escreva as linhas da tabuada de 1 x n até 9 x n no formato a x n = produto. Sem argumento, escreva só newline.",
        "Given a positive integer n, print its table from 1 x n through 9 x n using a x n = product. With no argument print only a newline.",
        [((str(n),), "".join(f"{i} x {n} = {n*i}\n" for i in range(1,10))) for n in (1,9,42)] + [((),"\n")],
        programa(r'''
    unsigned long long n;
    unsigned int i = 1;

    if (argc != 2)
    {
        write(1, "\n", 1);
        return 0;
    }
    n = read_number(argv[1]);
    while (i <= 9)
    {
        print_number(i, 10);
        write(1, " x ", 3);
        print_number(n, 10);
        write(1, " = ", 3);
        print_number(i * n, 10);
        write(1, "\n", 1);
        i++;
    }
    return 0;''', auxiliares=NUMBERS))

prova.p("add_prime_sum", "medium", "conversao argumentos",
        "Some todos os primos menores ou iguais ao argumento inteiro positivo. Para entrada ausente ou inválida, escreva 0. Termine com newline.",
        "Sum the primes through the positive integer argument. For an absent or invalid argument print zero. End with a newline.",
        [(("5",),"10\n"), (("10",),"17\n"), (("1",),"0\n"), (("-5",),"0\n"), ((),"0\n")],
        programa(r'''
    unsigned int limit = 0;
    unsigned int i = 2;
    unsigned long long sum = 0;

    if (argc == 2)
        limit = read_number(argv[1]);
    while (i <= limit)
    {
        if (is_prime(i))
            sum += i;
        i++;
    }
    print_number(sum, 10);
    write(1, "\n", 1);
    return 0;''', auxiliares=NUMBERS+"""
static int is_prime(unsigned int n)
{
    unsigned int divisor = 2;
    while (divisor <= n / divisor)
    {
        if (n % divisor == 0)
            return 0;
        divisor++;
    }
    return 1;
}
"""), permitidas=("write","exit"))

for reverse in (False, True):
    name = "rstr_capitalizer" if reverse else "str_capitalizer"
    pt, en = ("último", "last") if reverse else ("primeiro", "first")
    edge = "(!argv[arg][i + 1] || is_space(argv[arg][i + 1]))" if reverse else "(i == 0 || is_space(argv[arg][i - 1]))"
    prova.p(name, "medium", "strings argumentos",
        f"Para cada argumento, deixe maiúsculo o {pt} caractere de cada palavra quando ele for letra e deixe as demais letras minúsculas. Preserve espaços e tabulações. Escreva uma linha por argumento ou um newline se estiverem ausentes.",
        f"For each argument, uppercase the {en} character of each word if it is a letter, and lowercase all other letters. Preserve spaces and tabs. Print one line per argument, or a newline if there are none.",
        [(("aBC dEF","Ab1\tXY"), "abC deF\nab1\txY\n" if reverse else "Abc Def\nAb1\tXy\n"), ((),"\n"), (("  Q ",),"  Q \n")],
        programa(f'''
    int arg = 1;
    int i;
    char c;

    if (argc == 1)
        write(1, "\\n", 1);
    while (arg < argc)
    {{
        i = 0;
        while (argv[arg][i])
        {{
            c = argv[arg][i];
            if (c >= 'A' && c <= 'Z')
                c = c - 'A' + 'a';
            if (c >= 'a' && c <= 'z' && {edge})
                c = c - 'a' + 'A';
            write(1, &c, 1);
            i++;
        }}
        write(1, "\\n", 1);
        arg++;
    }}
    return 0;''', auxiliares=r'''
static int is_space(char c)
{
    return c == ' ' || c == '\t';
}
'''))
