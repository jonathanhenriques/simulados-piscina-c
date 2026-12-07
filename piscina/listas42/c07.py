from .base import Lista42
from .c04 import BASE_SIZE, PARSE

lista = Lista42("C07")
ALLOC = {"includes": "<stdlib.h>", "permitidas": ("malloc",)}
lista.f("ft_strdup", "medium", "malloc strings classicas",
    "Retorne uma cópia alocada de src com seu terminador, ou NULL se a alocação falhar.",
    "Return a newly allocated copy of src including its terminator, or NULL on allocation failure.",
    "char *@(char *src)",
    'char *r = @(argv[1]); if (!r || r == argv[1]) return 1; fputs(r, stdout); free(r);',
    [(("Lago",), "Lago"), (("",), ""), (("um dois",), "um dois")],
    """
    size_t length;
    size_t i;
    char *copy;

    length = 0;
    while (src[length] != '\\0')
        length++;
    copy = malloc(length + 1);
    if (copy == NULL)
        return NULL;
    i = 0;
    while (i < length)
    {
        copy[i] = src[i];
        i++;
    }
    copy[i] = '\\0';
    return copy;
    """, **ALLOC)

lista.f("ft_range", "medium", "malloc vetores",
    "Aloque e retorne os inteiros de min até antes de max. Para min ≥ max ou falha de alocação, retorne NULL.",
    "Allocate and return the integers from min inclusive to max exclusive. Return NULL when min ≥ max or allocation fails.",
    "int *@(int min, int max)",
    """
    int a = atoi(argv[1]), b = atoi(argv[2]);
    int *r = @(a, b);
    if (!r) fputs("NULL", stdout);
    else { for (int i = 0; i < b-a; i++) printf(i ? " %d" : "%d", r[i]); free(r); }
    """,
    [(("2", "5"), "2 3 4"), (("5", "2"), "NULL"), (("2", "2"), "NULL"), (("-2", "2"), "-2 -1 0 1")],
    """
    if (min >= max)
        return NULL;
    size_t length = (size_t)((long long)max - min);
    int *values = malloc(length * sizeof(*values));
    size_t i = 0;
    if (!values)
        return NULL;
    while (i < length)
    {
        values[i] = (int)((long long)i + min);
        i++;
    }
    return values;
    """, **ALLOC)
lista.f("ft_ultimate_range", "medium", "malloc vetores ponteiros",
    "Aloque os inteiros de min até antes de max, grave o endereço em range e retorne o tamanho. Para min ≥ max grave NULL e retorne zero. Em falha de alocação retorne -1.",
    "Allocate the integers from min inclusive to max exclusive, store their address through range and return their count. For min ≥ max set the pointer to NULL and return zero. On allocation failure return -1.",
    "int @(int **range, int min, int max)",
    """
    int marker = 0; int *range = &marker;
    int n = @(&range, atoi(argv[1]), atoi(argv[2]));
    if (range == &marker || (n == 0 && range) || (n > 0 && !range)) return 1;
    printf("%d", n);
    for (int i = 0; i < n; i++) printf(" %d", range[i]);
    free(range);
    """,
    [(("2", "5"), "3 2 3 4"), (("5", "2"), "0"), (("2", "2"), "0"), (("-2", "2"), "4 -2 -1 0 1")],
    """
    long long length = (long long)max - min;
    int i = 0;
    *range = NULL;
    if (length <= 0)
        return 0;
    if (length > INT_MAX)
        return -1;
    *range = malloc((size_t)length * sizeof(**range));
    if (!*range)
        return -1;
    while (i < length)
    {
        (*range)[i] = min + i;
        i++;
    }
    return (int)length;
    """, includes="<limits.h> <stdlib.h>", permitidas=("malloc",))

lista.f("ft_strjoin", "medium", "malloc strings",
    "Junte as primeiras size cadeias de strs usando sep entre vizinhas. Retorne a nova cadeia alocada. Com size zero, aloque uma cadeia vazia. Nos exemplos, o primeiro valor é o separador e os demais são as cadeias a juntar.",
    "Join the first size strings of strs with sep between neighboring entries. Return the allocated string. With size zero, allocate an empty string. The examples list the separator first and then the strings to join.",
    "char *@(int size, char **strs, char *sep)",
    'char *r = @(argc-2, argv+2, argv[1]); if (!r) return 1; fputs(r, stdout); free(r);',
    [(("/", "sol", "lua"), "sol/lua"), ((":", "", "x", ""), ":x:"), ((",",), ""), (("", "a", "b"), "ab")],
    """
    size_t total = 1;
    int i = 0;
    while (i < size)
    {
        if (i)
            total += length(sep);
        total += length(strs[i++]);
    }
    char *r = malloc(total);
    if (!r)
        return NULL;
    char *p = r;
    i = 0;
    while (i < size)
    {
        if (i)
            p = append(p, sep);
        p = append(p, strs[i++]);
    }
    *p = 0;
    return r;
    """, auxiliares="""
    static size_t length(const char *s)
    {
        size_t n = 0;
        while (s[n])
            n++;
        return n;
    }

    static char *append(char *dst, const char *src)
    {
        while (*src)
            *dst++ = *src++;
        return dst;
    }
    """, **ALLOC)

lista.f("ft_convert_base", "hard", "malloc conversao strings",
    "Leia nbr em base_from seguindo as regras de ft_atoi_base e devolva uma cadeia alocada em base_to. Use um único sinal - para negativos, sem espaços ou sinal +. Se uma base for inválida, retorne NULL.",
    "Read nbr in base_from under the ft_atoi_base parsing rules and return an allocated representation in base_to. Use one leading minus sign for negatives, with no whitespace or plus sign. Return NULL if either base is invalid.",
    "char *@(char *nbr, char *base_from, char *base_to)",
    'char *r = @(argv[1], argv[2], argv[3]); if (!r) fputs("NULL", stdout); else { fputs(r, stdout); free(r); }',
    [((" \t--+101", "01", "0123456789"), "5"), (("-42", "0123456789", "0123456789ABCDEF"), "-2A"),
     (("x", "xy", "01"), "0"), (("11", "01", "0"), "NULL"), (("a", "aba", "01"), "NULL"),
     (("-2147483648", "0123456789", "0123456789abcdef"), "-80000000")],
    """
    unsigned int source = base_size(base_from, 1);
    unsigned int target = base_size(base_to, 1);
    unsigned int value;
    unsigned int length = 1;
    int negative;
    if (!source || !target)
        return NULL;
    int n = parse_base(nbr, base_from, source);
    negative = n < 0;
    value = (unsigned int)n;
    if (negative)
        value = 0u - value;
    unsigned int rest = value;
    while (rest >= target)
    {
        length++;
        rest /= target;
    }
    length += negative;
    char *result = malloc(length + 1);
    if (!result)
        return NULL;
    result[length] = 0;
    while (length > (unsigned int)negative)
    {
        result[--length] = base_to[value % target];
        value /= target;
    }
    if (negative)
        result[0] = '-';
    return result;
    """,
    arquivos={"ft_convert_base2.c": BASE_SIZE + PARSE},
    auxiliares="unsigned int base_size(const char *base, int reject_space);\nint parse_base(const char *str, const char *base, unsigned int size);",
    includes="<stdlib.h>", permitidas=("malloc", "free"))

lista.f("ft_split", "hard", "malloc strings vetores",
    "Divida str usando cada byte de charset como separador. Aloque o vetor de palavras terminadas em zero, com NULL no fim do vetor. Omita palavras vazias e preserve str. Nos exemplos, cada par de colchetes contém uma palavra.",
    "Split str at any character in charset. Allocate an array of null-terminated words with a final NULL pointer. Skip empty fields and preserve str. In the examples, each pair of brackets contains one word.",
    "char **@(char *str, char *charset)",
    """
    char **words = @(argv[1], argv[2]);
    if (!words) return 1;
    for (int i = 0; words[i]; i++) { printf("[%s]", words[i]); free(words[i]); }
    free(words);
    """,
    [(("  a,,b;c,", " ,;"), "[a][b][c]"), (("x y", ""), "[x y]"), (("", ":"), ""), ((":::","::"), ""), (("one", " "), "[one]")],
    """
    const char *start = str;
    size_t word_count = count_words(str, charset);
    char **words = malloc((word_count + 1) * sizeof(*words));
    size_t i = 0;

    if (words == NULL)
        return NULL;
    while (i < word_count)
    {
        size_t length;

        while (*start && is_separator(*start, charset))
            start++;
        length = word_length(start, charset);
        words[i] = copy_word(start, length);
        if (words[i] == NULL)
            return NULL;
        start += length;
        i++;
    }
    words[i] = NULL;
    return words;
    """, auxiliares=r"""
    static int is_separator(char c, const char *charset)
    {
        while (*charset)
        {
            if (*charset == c)
                return 1;
            charset++;
        }
        return 0;
    }

    static size_t word_length(const char *s, const char *charset)
    {
        size_t length = 0;

        while (s[length] && !is_separator(s[length], charset))
            length++;
        return length;
    }

    static size_t count_words(const char *start, const char *charset)
    {
        size_t count = 0;

        while (*start)
        {
            while (*start && is_separator(*start, charset))
                start++;
            if (*start)
            {
                count++;
                start += word_length(start, charset);
            }
        }
        return count;
    }

    static char *copy_word(const char *start, size_t length)
    {
        char *word = malloc(length + 1);
        size_t i = 0;

        if (word == NULL)
            return NULL;
        while (i < length)
        {
            word[i] = start[i];
            i++;
        }
        word[i] = '\0';
        return word;
    }
    """, **ALLOC)
