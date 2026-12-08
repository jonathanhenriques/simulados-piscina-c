from .base import Prova, programa

prova = Prova("Exam")

prova.p("fprime", "hard", "conversao argumentos",
        "Escreva os fatores primos do argumento positivo em ordem crescente, separados por *. Para 1, escreva 1. Termine com newline.",
        "Print the positive argument's prime factors in ascending order, separated by *. Print 1 for input 1. End with a newline.",
        [(("42",),"2*3*7\n"), (("64",),"2*2*2*2*2*2\n"), (("97",),"97\n"), (("1",),"1\n"), ((),"\n")],
        r'''
        #include <stdio.h>
        #include <stdlib.h>

        int main(int argc, char **argv)
        {
            int n;
            int d = 2;
            int printed = 0;

            if (argc == 2)
            {
                n = atoi(argv[1]);
                while (d <= n / d)
                {
                    if (n % d == 0)
                    {
                        if (printed)
                            printf("*");
                        printf("%d",d);
                        printed = 1;
                        n /= d;
                    }
                    else
                        d++;
                }
                if (n > 1 || !printed)
                {
                    if (printed)
                        printf("*");
                    printf("%d",n);
                }
            }
            printf("\n");
            return 0;
        }
        ''', permitidas=("printf","atoi"))

prova.p("brainfuck", "hard", "vetores argumentos",
        "Interprete o código no primeiro argumento com 2048 células de um byte, inicialmente zeradas. Implemente > < + - . [ ]. Os outros caracteres são comentários. Colchetes podem estar aninhados.",
        "Interpret the first argument with 2048 initially zero byte cells. Implement > < + - . [ ]. Other characters are comments. Brackets can nest.",
        [(("++++++++[>++++++++<-]>+.",),"A"), (("[[.]]++++++++++.",),"\n"), (("comment",),""), ((),"")],
        programa(r'''
    unsigned char tape[2048];
    int index = 0;
    int cell = 0;
    int ip = 0;
    char op;

    while (index < 2048)
        tape[index++] = 0;
    if (argc < 2)
        return 0;
    while (argv[1][ip])
    {
        op = argv[1][ip];
        if (op == '>')
            cell++;
        else if (op == '<')
            cell--;
        if (cell < 0 || cell >= 2048)
            return 0;
        if (op == '+')
            tape[cell]++;
        else if (op == '-')
            tape[cell]--;
        else if (op == '.')
            write(1, &tape[cell], 1);
        else if (op == '[' && tape[cell] == 0)
            ip = matching(argv[1], ip, 1);
        else if (op == ']' && tape[cell] != 0)
            ip = matching(argv[1], ip, -1);
        ip++;
    }
    return 0;''', auxiliares=r'''
static int matching(const char *code, int ip, int direction)
{
    int depth = 1;

    while (depth != 0)
    {
        ip += direction;
        if (code[ip] == '[')
            depth += direction;
        else if (code[ip] == ']')
            depth -= direction;
    }
    return ip;
}
'''), permitidas=("write","malloc","free"))

prova.p("check_mate", "hard", "vetores argumentos",
        "Cada argumento é uma linha de um tabuleiro quadrado. Escreva Success se P, B, R ou Q ameaçar K, ou Fail caso contrário. Peões atacam na diagonal para cima. Uma peça bloqueia a passagem de outra. Sem tabuleiro, escreva só newline.",
        "Each argument is one row of a square board. Print Success if P, B, R or Q attacks K, and Fail otherwise. Pawns attack diagonally upward. Pieces block other pieces. With no board, print only a newline.",
        [(("....",".K..","..P.","...."),"Success\n"), (("R.K","...","..."),"Success\n"),
         (("RPK","...","..."),"Fail\n"), (("B..","...","..K"),"Success\n"), ((),"\n")],
        programa(r'''
    int n = argc - 1;
    int y = 0;
    int x;

    if (!n)
    {
        write(1, "\n", 1);
        return 0;
    }
    while (y < n)
    {
        x = 0;
        while (x < n)
        {
            if (argv[y+1][x] == 'K' && attacked(argv+1,n,x,y))
            {
                write(1, "Success\n", 8);
                return 0;
            }
            x++;
        }
        y++;
    }
    write(1, "Fail\n", 5);
    return 0;''', auxiliares="""
static int attacked(char **board,int n,int x,int y)
{
    int dx = -1;
    int dy;
    int distance;
    int col;
    int row;
    char piece;

    while (dx <= 1)
    {
        dy = -1;
        while (dy <= 1)
        {
            distance = 1;
            while (dx || dy)
            {
                col = x + distance*dx;
                row = y + distance*dy;
                if (col < 0 || col >= n || row < 0 || row >= n)
                    break;
                piece = board[row][col];
                if (piece == 'Q' || (piece == 'P' && dy == 1 && dx && distance == 1)
                    || (piece == 'B' && dx && dy) || (piece == 'R' && (!dx || !dy)))
                    return 1;
                if (piece == 'B' || piece == 'R' || piece == 'P' || piece == 'K')
                    break;
                distance++;
            }
            dy++;
        }
        dx++;
    }
    return 0;
}
"""), permitidas=("write","malloc","free"))

prova.p("biggest_pal", "hard", "strings",
        "Mostre a maior substring palíndroma de um argumento em minúsculas. Em empate, use a última. Termine com newline.",
        "Print the longest palindromic substring of one lowercase argument. On a tie print the last one. End with a newline.",
        [(("abcba",),"abcba\n"), (("abc",),"c\n"), (("abcbbbc",),"cbbbc\n"), (("abbaqdeed",),"deed\n"), ((),"\n")],
        programa(r'''
    int size = 0;
    int center = 0;
    int start = 0;
    int best = 0;
    int i;

    if (argc == 2)
    {
        while (argv[1][size])
            size++;
        while (center < size * 2)
        {
            i = center / 2;
            while (i >= 0 && center-i < size && argv[1][i] == argv[1][center-i])
            {
                if (center - i - i + 1 >= best)
                {
                    start = i;
                    best = center - i - i + 1;
                }
                i--;
            }
            center++;
        }
        write(1, &argv[1][start], best);
    }
    write(1, "\n", 1);
    return 0;'''))

prova.p("options", "hard", "bits argumentos",
        "Cada opção -abc ativa os bits de a, b e c a partir do bit 0. Mostre os 32 bits do mais significativo ao menos significativo, em quatro grupos de oito. Use a mensagem de ajuda sem opções ou com h e Invalid Option para uma opção inválida.",
        "Each option -abc sets bits a, b and c starting at bit 0. Print 32 bits from most significant to least significant in four groups of eight. Show usage with no options or with h, and Invalid Option for invalid options.",
        [((),"options: abcdefghijklmnopqrstuvwxyz\n"), (("-abc","-ijk"),"00000000 00000000 00000111 00000111\n"),
         (("-z",),"00000010 00000000 00000000 00000000\n"), (("-abc","-hijk"),"options: abcdefghijklmnopqrstuvwxyz\n"),
         (("-%",),"Invalid Option\n")],
        programa(r'''
    unsigned int bits = 0;
    int arg = 1;
    int i;
    char c;

    if (argc == 1)
        return help();
    while (arg < argc)
    {
        if (argv[arg][0] != '-' || !argv[arg][1])
            return invalid();
        i = 1;
        while (argv[arg][i])
        {
            c = argv[arg][i++];
            if (c == 'h')
                return help();
            if (c < 'a' || c > 'z')
                return invalid();
            bits |= 1u << (c - 'a');
        }
        arg++;
    }
    i = 31;
    while (i >= 0)
    {
        c = '0' + ((bits >> i) & 1u);
        write(1, &c, 1);
        if (i && i % 8 == 0)
            write(1, " ", 1);
        i--;
    }
    write(1, "\n", 1);
    return 0;''', auxiliares=r'''
static int help(void)
{
    write(1, "options: abcdefghijklmnopqrstuvwxyz\n", 36);
    return 0;
}

static int invalid(void)
{
    write(1, "Invalid Option\n", 15);
    return 0;
}
'''))

prova.f("print_memory", "hard", "bits strings",
        "Exiba até 16 bytes por linha, pares de bytes em hexadecimal minúsculo e uma coluna ASCII. Use pontos para bytes não imprimíveis. A coluna hexadecimal ocupa 40 caracteres incluindo espaços.",
        "Print up to sixteen bytes per line, in lowercase hexadecimal byte pairs, then an ASCII column. Use dots for nonprintable bytes. The hex column occupies 40 characters including spaces.",
        "void @(const void *addr, size_t size)", '@(argv[1], strlen(argv[1]));',
        [(("AB\t",), "4142 09".ljust(40)+"AB.\n"), (("ABCDEFGHIJKLMNOPQ",),
          "4142 4344 4546 4748 494a 4b4c 4d4e 4f50 "+"ABCDEFGHIJKLMNOP\n"+"51".ljust(40)+"Q\n"), (("",),"")],
        r"""
        const unsigned char *bytes = addr;
        size_t count;
        size_t i;
        char c;

        while (size)
        {
            count = size;
            if (count > 16)
                count = 16;
            hex_row(bytes,count);
            i = 0;
            while (i < count)
            {
                c = '.';
                if (bytes[i] >= 32 && bytes[i] <= 126)
                    c = bytes[i];
                write(1,&c,1);
                i++;
            }
            write(1,"\n",1);
            bytes += count;
            size -= count;
        }
        """, includes="<unistd.h> <stddef.h>", **{"permitidas":("write",)},
        auxiliares="""
        static void hex_row(const unsigned char *bytes,size_t count)
        {
            const char *hex = "0123456789abcdef";
            size_t i = 0;
            while (i < 16)
            {
                if (i < count)
                {
                    write(1,&hex[bytes[i]/16],1);
                    write(1,&hex[bytes[i]%16],1);
                }
                else
                    write(1,"  ",2);
                if (i % 2)
                    write(1," ",1);
                i++;
            }
        }
        """)

prova.p("rpn_calc", "hard", "conversao argumentos",
        "Avalie uma expressão pós-fixa recebida como único argumento. Separe números e operadores com espaços. Use + - * / %. Escreva Error para expressão inválida ou aridade errada, e termine com newline.",
        "Evaluate one postfix expression given as a single argument. Separate numbers and operators with spaces. Support + - * / %. Print Error for invalid input or a wrong argument count, then a newline.",
        [(("1 2 * 3 * 4 +",),"10\n"), (("10 -3 /",),"-3\n"), (("1 2 3 4 +",),"Error\n"),
         (("1 0 /",),"Error\n"), (("2 +",),"Error\n"), (("x",),"Error\n"), ((),"Error\n")],
        r'''
        #include <limits.h>
        #include <stdio.h>
        #include <stdlib.h>

        static int calculate(long long a,long long b,char op,long long *result)
        {
            if (op == '+') *result = a+b;
            else if (op == '-') *result = a-b;
            else if (op == '*') *result = a*b;
            else if (op == '/' && b != 0) *result = a/b;
            else if (op == '%' && b != 0) *result = a%b;
            else return 0;
            return *result >= INT_MIN && *result <= INT_MAX;
        }

        static int evaluate(char *text,long long *stack,int *out)
        {
            int used = 0;
            char *start;
            long long value;
            int sign;

            while (*text)
            {
                while (*text == ' ') text++;
                if (!*text) break;
                start = text;
                sign = 1;
                if (*text == '-' || *text == '+')
                {
                    if (*text == '-') sign = -1;
                    text++;
                }
                if (*text >= '0' && *text <= '9')
                {
                    value = 0;
                    while (*text >= '0' && *text <= '9')
                    {
                        value = value * 10 + (*text++ - '0');
                        if (value * sign < INT_MIN || value * sign > INT_MAX) return 0;
                    }
                    stack[used++] = value * sign;
                }
                else
                {
                    text = start + 1;
                    if (used < 2 || !calculate(stack[used-2],stack[used-1],*start,stack+used-2))
                        return 0;
                    used--;
                }
                if (*text && *text != ' ') return 0;
            }
            if (used != 1) return 0;
            *out = stack[0];
            return 1;
        }

        int main(int argc,char **argv)
        {
            size_t length = 0;
            long long *stack;
            int result;

            if (argc == 2)
            {
                while (argv[1][length]) length++;
                stack = malloc((length+1)*sizeof(*stack));
                if (stack && evaluate(argv[1],stack,&result))
                {
                    printf("%d\n",result);
                    free(stack);
                    return 0;
                }
                free(stack);
            }
            printf("Error\n");
            return 0;
        }
        ''', permitidas=("atoi","printf","write","malloc","free"))


prova.p("brackets", "hard", "strings",
        "Para cada argumento, escreva OK se (), [] e {} estiverem balanceados na ordem correta e Error caso contrário. Ignore os demais caracteres. Sem argumentos, escreva só newline.",
        "For each argument print OK when (), [] and {} are properly nested, and Error otherwise. Ignore other characters. With no arguments print only a newline.",
        [(("([x])","([)]","{a}",""),"OK\nError\nOK\nOK\n"), (("]", "([", "none"),"Error\nError\nOK\n"), ((),"\n")],
        programa(r'''
    int i = 1;
    if (argc == 1)
        write(1,"\n",1);
    while (i < argc)
    {
        if (balanced(argv[i]))
            write(1,"OK\n",3);
        else
            write(1,"Error\n",6);
        i++;
    }
    return 0;''', auxiliares="""
static int balanced(const char *s)
{
    size_t length = 0;
    size_t used = 0;
    char c;
    char expected;

    while (s[length]) length++;
    char pending[length+1];
    while (*s)
    {
        c = *s++;
        if (c == '(') pending[used++] = ')';
        else if (c == '[') pending[used++] = ']';
        else if (c == '{') pending[used++] = '}';
        else if (c == ')' || c == ']' || c == '}')
        {
            if (!used) return 0;
            expected = pending[--used];
            if (expected != c) return 0;
        }
    }
    return used == 0;
}
"""))
