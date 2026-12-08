from dataclasses import replace

from ..banco import caso
from .base import Prova, programa

prova = Prova("Exam")

prova.p("count_alpha", "hard", "strings argumentos",
        "Conte letras sem distinguir a caixa e mostre cada letra minúscula na ordem da primeira ocorrência, usando o formato 1a, 2b. Termine com newline.",
        "Count letters case-insensitively and print each lowercase letter in first-occurrence order, using a format such as 1a, 2b. End with a newline.",
        [(("abbcc",),"1a, 2b, 2c\n"), (("My Hyze 47y 7.",),"1m, 3y, 1h, 1z, 1e\n"), (("",),"\n"), ((),"\n")],
        r'''
        #include <stdio.h>

        int main(int argc,char **argv)
        {
            unsigned int counts[26];
            char order[26];
            int used = 0;
            int i = 0;
            char c;

            while (i < 26) counts[i++] = 0;
            if (argc == 2)
            {
                i = 0;
                while (argv[1][i])
                {
                    c = argv[1][i++];
                    if (c >= 'A' && c <= 'Z') c += 'a'-'A';
                    if (c >= 'a' && c <= 'z')
                    {
                        if (!counts[c-'a']) order[used++] = c;
                        counts[c-'a']++;
                    }
                }
            }
            i = 0;
            while (i < used)
            {
                c = order[i];
                if (i) printf(", ");
                printf("%u%c",counts[c-'a'],c);
                i++;
            }
            printf("\n");
            return 0;
        }
        ''', permitidas=("write","printf"))

prova.p("ord_alphlong", "hard", "strings vetores",
        "Ordene as palavras pelo tamanho e depois alfabeticamente, ignorando maiúsculas e preservando a ordem de empates. Use uma linha por tamanho e um espaço entre palavras do mesmo tamanho. Preserve duplicatas.",
        "Sort words by length and then case-insensitive alphabetical order, preserving the order of ties. Use one line per length, single spaces between words of the same length, and keep duplicates.",
        [(("After all this time Always said Snape",),"all\nsaid this time\nAfter Snape\nAlways\n"),
         (("A a b B cc ca cd",),"A a b B\nca cc cd\n"), ((" \t ",),"\n"), ((),"\n")],
        programa(r'''
    size_t length = 0;
    size_t count = 0;
    size_t i = 0;
    const char *text;
    struct word *words;

    if (argc == 2)
    {
        text = argv[1];
        while (text[length]) length++;
        words = malloc((length+1) * sizeof(*words));
        if (!words) return 0;
        while (*text)
        {
            while (space(*text)) text++;
            if (!*text) break;
            words[count].start = text;
            while (*text && !space(*text)) text++;
            words[count].length = text - words[count].start;
            count++;
        }
        sort(words,count);
        while (i < count)
        {
            if (i && words[i].length == words[i-1].length) write(1," ",1);
            else if (i) write(1,"\n",1);
            write(1,words[i].start,words[i].length);
            i++;
        }
        free(words);
    }
    write(1,"\n",1);
    return 0;''', auxiliares=r'''
#include <stdlib.h>

struct word { const char *start; size_t length; };

static int space(char c)
{
    return c == ' ' || c == '\t';
}

static char lower(char c)
{
    if (c >= 'A' && c <= 'Z') return c - 'A' + 'a';
    return c;
}

static int after(struct word a,struct word b)
{
    size_t i = 0;

    if (a.length != b.length) return a.length > b.length;
    while (i < a.length && lower(a.start[i]) == lower(b.start[i])) i++;
    return i < a.length && lower(a.start[i]) > lower(b.start[i]);
}

static void sort(struct word *words,size_t count)
{
    size_t i = 1;
    size_t j;
    struct word saved;
    while (i < count)
    {
        j = i;
        saved = words[i];
        while (j && after(words[j-1],saved))
        {
            words[j] = words[j-1];
            j--;
        }
        words[j] = saved;
        i++;
    }
}
'''), permitidas=("write","malloc","free"))

MAGNITUDE = """
#include <stdlib.h>

static const char *magnitude(const char *text)
{
    if (*text == '-') text++;
    while (*text == '0' && text[1]) text++;
    return text;
}

static size_t length(const char *text)
{
    size_t n = 0;
    while (text[n]) n++;
    return n;
}
"""
SUM = """
static int smaller(const char *a,const char *b)
{
    size_t na = length(a);
    size_t nb = length(b);

    if (na != nb) return na < nb;
    while (*a && *a == *b)
    {
        a++;
        b++;
    }
    return *a < *b;
}

static char *combine(const char *a,const char *b,int subtract)
{
    size_t i=length(a), j=length(b), pos=i+1;
    char *result = malloc(pos+1);
    int carry = 0;
    int value;

    if (!result) return NULL;
    result[pos] = 0;
    while (pos)
    {
        value = carry;
        if (i) value += a[--i]-'0';
        if (j)
        {
            if (subtract) value -= b[--j]-'0';
            else value += b[--j]-'0';
        }
        carry = 0;
        if (value < 0)
        {
            value += 10;
            carry = -1;
        }
        else if (value >= 10)
        {
            value -= 10;
            carry = 1;
        }
        result[--pos] = '0' + value;
    }
    return result;
}
"""
PRODUCT = """
static char *multiply(const char *a,const char *b)
{
    size_t na = length(a), nb = length(b), size = na + nb;
    char *result = malloc(size + 1);
    size_t i, j, k;
    int value, carry;

    if (!result) return NULL;
    i = 0;
    while (i < size) result[i++] = '0';
    result[size] = 0;
    i = na;
    while (i)
    {
        i--;
        j = nb;
        carry = 0;
        while (j)
        {
            j--;
            k = i + j + 1;
            value = (a[i]-'0') * (b[j]-'0') + result[k]-'0' + carry;
            result[k] = '0' + value % 10;
            carry = value / 10;
        }
        result[i] = '0' + carry;
    }
    return result;
}
"""
for name, op, en, expression, helpers in (
    ("infin_add","Some","Add","combine(a,b,different)",SUM),
    ("infin_mult","Multiplique","Multiply","multiply(a,b)",PRODUCT),
):
    addition = name == "infin_add"
    pairs = (("999","1"),("-", "-"),("-12","40"),("-030","-4"),("-12","000"),("-100","100"),("879879087","67548976597"))
    pairs = tuple(pair for pair in pairs if pair[0] != "-")
    middle = """
    int different = negative != (argv[2][0] == '-');
    if (smaller(a,b))
    {
        digits = a;
        a = b;
        b = digits;
        negative = argv[2][0] == '-';
    }
""" if addition else """
    negative = negative != (argv[2][0] == '-');
"""
    prova.p(name,"hard","conversao malloc",
        f"{op} os dois inteiros decimais passados como texto, com sinal - opcional e sem limite fixo de dígitos. Escreva o resultado exato seguido de newline.",
        f"{en} the two decimal integers given as strings, allowing a leading minus sign and arbitrary digit count. Print the exact result followed by a newline.",
        [(p,str(int(p[0])+int(p[1]) if addition else int(p[0])*int(p[1]))+"\n") for p in pairs],
        programa(r'''
    const char *a;
    const char *b;
    const char *digits;
    char *result;
    int negative;

    if (argc != 3) return 0;
    a = magnitude(argv[1]);
    b = magnitude(argv[2]);
    negative = argv[1][0] == '-';
'''+middle+f'    result = {expression};\n'+r'''
    if (!result) return 0;
    digits = magnitude(result);
    if (negative && *digits != '0') write(1,"-",1);
    write(1,digits,length(digits));
    write(1,"\n",1);
    free(result);
    return 0;''', auxiliares=MAGNITUDE+helpers), permitidas=("write","malloc","free"))

prova.p("count_island", "hard", "vetores fluxos",
        "Leia um arquivo retangular de pontos e X. Numere ilhas de 0 a 9 por ordem da primeira célula, ligando os X por lados. Escreva o mapa ou só newline se ele estiver vazio ou inválido.",
        "Read a rectangular file of periods and X. Number its four-connected X islands from 0 to 9 in first-cell order. Print the map, or only a newline for invalid or empty input.",
        [], r'''
        #include <fcntl.h>
        #include <stdlib.h>
        #include <unistd.h>

        static char *read_map(int fd,size_t *length)
        {
            size_t capacity = 1024;
            size_t i;
            char *map = malloc(capacity);
            char *bigger;
            ssize_t n;

            if (!map) return NULL;
            while (1)
            {
                if (*length == capacity)
                {
                    capacity *= 2;
                    bigger = malloc(capacity);
                    if (!bigger) { free(map); return NULL; }
                    i = 0;
                    while (i < *length) { bigger[i] = map[i]; i++; }
                    free(map);
                    map = bigger;
                }
                n = read(fd,map+*length,capacity-*length);
                if (n < 0) { free(map); return NULL; }
                if (!n) return map;
                *length += n;
            }
        }

        static size_t validate(const char *map,size_t n)
        {
            size_t width = 0;
            size_t i = 0;
            if (!n) return 0;
            while (width < n && map[width] != '\n') width++;
            width++;
            if (width < 2 || width > 1024) return 0;
            while (i < n)
            {
                if (i % width == width - 1)
                {
                    if (map[i] != '\n') return 0;
                }
                else if (map[i] != 'X' && map[i] != '.') return 0;
                i++;
            }
            if (n % width != 0 && n % width != width - 1) return 0;
            return width;
        }

        static void visit(char *map,size_t index,char color,size_t *queue,size_t *count)
        {
            if (map[index] == 'X')
            {
                map[index] = color;
                queue[(*count)++] = index;
            }
        }

        static void fill(char *map,size_t n,size_t width,size_t first,char color,size_t *queue)
        {
            size_t count = 0;
            size_t index;
            visit(map,first,color,queue,&count);
            while (count)
            {
                index = queue[--count];
                if (index % width) visit(map,index-1,color,queue,&count);
                if (index+1 < n && (index+1) % width) visit(map,index+1,color,queue,&count);
                if (index >= width) visit(map,index-width,color,queue,&count);
                if (width < n-index) visit(map,index+width,color,queue,&count);
            }
        }

        static int label(char *map,size_t n,size_t width)
        {
            size_t *queue = malloc(n*sizeof(*queue));
            size_t i = 0;
            char color = '0';
            if (!queue) return 0;
            while (i < n)
            {
                if (map[i] == 'X')
                {
                    if (color > '9') { free(queue); return 0; }
                    fill(map,n,width,i,color,queue);
                    color++;
                }
                i++;
            }
            free(queue);
            return 1;
        }

        int main(int argc,char **argv)
        {
            int fd;
            char *map = NULL;
            size_t n = 0;
            size_t width;
            if (argc == 2)
            {
                fd = open(argv[1],O_RDONLY);
                if (fd >= 0)
                {
                    map = read_map(fd,&n);
                    close(fd);
                }
            }
            if (map)
            {
                width = validate(map,n);
                if (width && label(map,n,width))
                {
                    write(1,map,n);
                    if (map[n-1] != '\n') write(1,"\n",1);
                    free(map);
                    return 0;
                }
                free(map);
            }
            write(1,"\n",1);
            return 0;
        }
        ''', permitidas=("open","close","read","write","malloc","free"))

ex = prova.exercicios["count_island"]
prova.exercicios[ex.nome] = replace(ex, casos=(
    replace(caso(("map.txt",),"0.1\n00.\n..2\n"), arquivos=(("map.txt","X.X\nXX.\n..X\n"),)),
    replace(caso(("map.txt",),"0.\n.1\n"), arquivos=(("map.txt","X.\n.X\n"),)),
    replace(caso(("invalid",),"\n"), arquivos=(("invalid","XX\nX\n"),)),
    caso(("missing",),"\n"), caso((),"\n"),
))
