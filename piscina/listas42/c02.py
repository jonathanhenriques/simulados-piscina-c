from dataclasses import replace

from .base import Lista42

lista = Lista42("C02")
TXT = "strings ponteiros classicas"

lista.f("ft_strcpy", "easy", TXT,
    "Copie src para dest, incluindo o byte nulo. Retorne o endereço original de dest.",
    "Copy src into dest including its null byte, and return the original dest pointer.",
    "char *@(char *dest, char *src)",
    'char dest[64]; memset(dest, 33, sizeof(dest)); char *r = @(dest, argv[1]); printf("%d|%s", r == dest, dest);',
    [(("Lua",), "1|Lua"), (("",), "1|"), (("um dois",), "1|um dois")],
    """
    int i = 0;
    while (src[i])
    {
        dest[i] = src[i];
        i++;
    }
    dest[i] = 0;
    return dest;
    """)
lista.f("ft_strncpy", "medium", TXT,
    "Escreva exatamente n bytes em dest. Copie src até n bytes e complete com zeros se src acabar antes. Retorne dest.",
    "Write exactly n bytes to dest, copying from src and padding with zero bytes if src ends early. Return dest.",
    "char *@(char *dest, char *src, unsigned int n)",
    """
    char dest[64];
    unsigned int n = atoi(argv[2]);
    memset(dest, '!', sizeof(dest));
    char *r = @(dest, argv[1], n);
    printf("%d|", r == dest);
    for (unsigned int i = 0; i <= n; i++) putchar(dest[i] ? dest[i] : '.');
    """,
    [(("Rio", "5"), "1|Rio..!"), (("lua", "2"), "1|lu!"), (("x", "0"), "1|!"), (("", "3"), "1|...!")],
    """
    unsigned int i = 0;
    while (i < n && src[i])
    {
        dest[i] = src[i];
        i++;
    }
    while (i < n)
        dest[i++] = 0;
    return dest;
    """)

for suffix, pt, en, cond, yes, no in (
    ("alpha", "letras ASCII", "ASCII letters", "(*str >= 'A' && *str <= 'Z') || (*str >= 'a' && *str <= 'z')", "Az", "a-"),
    ("numeric", "dígitos decimais", "decimal digits", "*str >= '0' && *str <= '9'", "092", "a0"),
    ("lowercase", "letras minúsculas ASCII", "lowercase ASCII letters", "*str >= 'a' && *str <= 'z'", "az", "Az"),
    ("uppercase", "letras maiúsculas ASCII", "uppercase ASCII letters", "*str >= 'A' && *str <= 'Z'", "AZ", "Az"),
    ("printable", "bytes ASCII de 32 a 126", "ASCII bytes 32 through 126", "*str >= 32 && *str <= 126", " ~", "\t"),
):
    lista.f(f"ft_str_is_{suffix}", "easy", "strings caracteres",
        f"Retorne 1 se todos os bytes forem {pt}, inclusive para a cadeia vazia. Retorne 0 nos outros casos.",
        f"Return 1 if every byte is among {en}, including for the empty string. Otherwise return 0.",
        "int @(char *str)", 'printf("%d", @(argv[1]));',
        [((yes,), "1"), ((no,), "0"), (("",), "1")],
        f"while (*str)\n{{\n    if (!({cond}))\n        return 0;\n    str++;\n}}\nreturn 1;")

FORMATADO = 'char *r = @(argv[1]); printf("%d|%s", r == argv[1], argv[1]);'
for nome, origem, final, pt, en, out in (
    ("ft_strupcase", "'a'", "'z'", "maiúsculas", "uppercase", "ABC-9"),
    ("ft_strlowcase", "'A'", "'Z'", "minúsculas", "lowercase", "abc-9"),
):
    delta = "'A' - 'a'" if nome == "ft_strupcase" else "'a' - 'A'"
    lista.f(nome, "easy", TXT, f"Converta todas as letras ASCII para {pt} no próprio str. Retorne str.",
        f"Convert ASCII letters to {en} within str and return the same pointer.",
        "char *@(char *str)", FORMATADO, [(("AbC-9",), "1|" + out), (("",), "1|"), (("012",), "1|012")],
        f"char *p = str;\nwhile (*p)\n{{\n    if (*p >= {origem} && *p <= {final})\n        *p += {delta};\n    p++;\n}}\nreturn str;")

lista.f("ft_strcapitalize", "medium", TXT,
    "Uma palavra é uma sequência de letras ASCII ou dígitos. Em cada palavra, passe a primeira letra para maiúscula se ela estiver na primeira posição e deixe as letras seguintes minúsculas. Altere e retorne str.",
    "A word is a run of ASCII letters or digits. Uppercase its first character if it is a letter, and lowercase the remaining letters. Change and return str.",
    "char *@(char *str)", FORMATADO,
    [(("sALUT, 42mOTS+oUI-ca",), "1|Salut, 42mots+Oui-Ca"), (("tEST\tRUA",), "1|Test\tRua"), (("",), "1|")],
    """
    char *p = str;
    int first = 1;
    while (*p)
    {
        if (first && *p >= 'a' && *p <= 'z')
            *p -= 'a' - 'A';
        else if (!first && *p >= 'A' && *p <= 'Z')
            *p += 'a' - 'A';
        first = !((*p >= 'A' && *p <= 'Z') || (*p >= 'a' && *p <= 'z') || (*p >= '0' && *p <= '9'));
        p++;
    }
    return str;
    """)
lista.f("ft_strlcpy", "medium", TXT,
    "Retorne o comprimento de src. Se size for positivo, copie no máximo size - 1 bytes e termine dest com zero. Se size for zero, não escreva em dest.",
    "Return the length of src. For positive size, copy at most size - 1 bytes and null-terminate dest. At size zero, leave dest untouched.",
    "unsigned int @(char *dest, char *src, unsigned int size)",
    'char dest[64] = "!"; unsigned int n = @(dest, argv[1], atoi(argv[2])); printf("%u|%s", n, dest);',
    [(("lago", "3"), "4|la"), (("x", "0"), "1|!"), (("x", "1"), "1|"), (("", "4"), "0|")],
    """
    unsigned int n = 0;
    while (src[n])
    {
        if (n + 1 < size)
            dest[n] = src[n];
        n++;
    }
    if (size)
    {
        unsigned int end = n;
        if (end >= size)
            end = size - 1;
        dest[end] = 0;
    }
    return n;
    """)
lista.f("ft_putstr_non_printable", "medium", "strings caracteres write",
    "Exiba str preservando os bytes ASCII imprimíveis. Para cada outro byte antes do zero final, escreva uma barra invertida seguida de dois dígitos hexadecimais minúsculos.",
    "Write str, keeping printable ASCII as-is. For every other byte before the null terminator, emit a backslash and two lowercase hexadecimal digits.",
    "void @(char *str)", "@(argv[1]);",
    [(("A\tB\n",), r"A\09B\0a"), ((" abc ",), " abc "), (("\x01\x7f",), r"\01\7f"), (("",), "")],
    r"""
    const char *hex = "0123456789abcdef";
    while (*str)
    {
        unsigned char c = (unsigned char)*str;
        char escaped[3] = {'\\', hex[c >> 4], hex[c & 15]};
        if (c < 32 || c > 126)
            write(1, escaped, 3);
        else
            write(1, str, 1);
        str++;
    }
    """, permitidas=("write",), includes="<unistd.h>")


def linhas_memoria(data):
    rows = []
    for offset in range(0, len(data), 16):
        chunk = data[offset:offset+16]
        padded = chunk.hex().ljust(32)
        hexes = " ".join(padded[i:i+4] for i in range(0, 32, 4))
        printable = "".join(chr(c) if 32 <= c <= 126 else "." for c in chunk)
        rows.append(f"{offset:016x}: {hexes} {printable}\n")
    return "".join(rows)


lista.f("ft_print_memory", "hard", "bits strings write",
        "Escreva a memória em linhas de até 16 bytes. Mostre o endereço inicial em hexadecimal, dois bytes hexadecimais por grupo e uma coluna ASCII com pontos para bytes não imprimíveis. Complete a coluna hexadecimal com espaços. Com tamanho zero não escreva nada. Devolva addr.",
        "Display memory in rows of up to 16 bytes. Print the starting address in hexadecimal, hexadecimal bytes in pairs, and an ASCII column with dots for nonprintable bytes. Pad the hexadecimal column with spaces. Print nothing for size zero, and return addr.",
        "void *@(void *addr, unsigned int size)",
        r'''
        unsigned int n=(unsigned int)atoi(argv[2]);
        printf("%016llx\n",(unsigned long long)(uintptr_t)argv[1]); fflush(stdout);
        if (@(argv[1],n)!=argv[1]) return 1;
        ''',
        [((s,str(n)),linhas_memoria((s.encode("ascii")+b"\0")[:n]))
         for s,n in (("Hello\tworld",12),("ABCDEFGHIJKLMNOPQ",17),("nothing",0),("",1))],
        r'''
        const char *digits = "0123456789abcdef";
        unsigned char *bytes = addr;
        unsigned int offset = 0;
        while (offset < size)
        {
            uintptr_t address = (uintptr_t)(bytes + offset);
            char line[80];
            unsigned int j = 16;
            unsigned int pos = 16;
            unsigned int count = size - offset;
            if (count > 16)
                count = 16;
            while (j)
            {
                line[--j] = digits[address % 16];
                address /= 16;
            }
            line[pos++] = ':';
            line[pos++] = ' ';
            while (j < 16)
            {
                if (j < count)
                {
                    line[pos++] = digits[bytes[offset + j] >> 4];
                    line[pos++] = digits[bytes[offset + j] & 15];
                }
                else
                {
                    line[pos++] = ' ';
                    line[pos++] = ' ';
                }
                if (j % 2)
                    line[pos++] = ' ';
                j++;
            }
            j = 0;
            while (j < count)
            {
                unsigned char c = bytes[offset + j];
                if (c < 32 || c > 126)
                    c = '.';
                line[pos++] = (char)c;
                j++;
            }
            line[pos++] = '\n';
            write(1, line, pos);
            offset += count;
        }
        return addr;
        ''',
        includes="<unistd.h> <stdint.h>", preludio="#include <stdint.h>", permitidas=("write",))

lista.exercicios["ft_print_memory"] = replace(lista.exercicios["ft_print_memory"], normalizacao="memory-address")
