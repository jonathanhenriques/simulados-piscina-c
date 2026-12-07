from dataclasses import replace

from .base import Lista42

lista = Lista42("C02")
TXT = "strings ponteiros classicas"

lista.f("ft_strcpy", "easy", TXT,
    "Copie src para dest, incluindo o byte nulo. Retorne o endereço original de dest.",
    "Copy src into dest including its null byte, and return the original dest pointer.",
    "char *@(char *dest, char *src)",
    'char dest[64]; memset(dest, 33, sizeof(dest)); if (@(dest, argv[1]) != dest) return 1; fputs(dest, stdout);',
    [(("Lua",), "Lua"), (("",), ""), (("um dois",), "um dois")],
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
    "Escreva exatamente n bytes em dest. Copie src até n bytes e complete com zeros se src acabar antes. Retorne dest. Nos exemplos, cada byte zero aparece como \\0.",
    "Write exactly n bytes to dest, copying from src and padding with zero bytes if src ends early. Return dest. In the examples, each zero byte appears as \\0.",
    "char *@(char *dest, char *src, unsigned int n)",
    r"""
    char dest[64];
    unsigned int n = atoi(argv[2]);
    memset(dest, '!', sizeof(dest));
    if (@(dest, argv[1], n) != dest || dest[n] != '!')
        return 1;
    for (unsigned int i = 0; i < n; i++)
    {
        if (dest[i] == '\0')
            fputs("\\0", stdout);
        else
            putchar(dest[i]);
    }
    """,
    [(("Rio", "5"), r"Rio\0\0"), (("lua", "2"), "lu"), (("x", "0"), ""), (("", "3"), r"\0\0\0")],
    """
    unsigned int i = 0;
    while (i < n && src[i])
    {
        dest[i] = src[i];
        i++;
    }
    while (i < n)
    {
        dest[i] = '\\0';
        i++;
    }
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

FORMATADO = 'if (@(argv[1]) != argv[1]) return 1; fputs(argv[1], stdout);'
for nome, origem, final, pt, en, out in (
    ("ft_strupcase", "'a'", "'z'", "maiúsculas", "uppercase", "ABC-9"),
    ("ft_strlowcase", "'A'", "'Z'", "minúsculas", "lowercase", "abc-9"),
):
    delta = "'A' - 'a'" if nome == "ft_strupcase" else "'a' - 'A'"
    lista.f(nome, "easy", TXT, f"Converta todas as letras ASCII para {pt} no próprio str. Retorne str.",
        f"Convert ASCII letters to {en} within str and return the same pointer.",
        "char *@(char *str)", FORMATADO, [(("AbC-9",), out), (("",), ""), (("012",), "012")],
        f"char *p = str;\nwhile (*p)\n{{\n    if (*p >= {origem} && *p <= {final})\n        *p += {delta};\n    p++;\n}}\nreturn str;")

lista.f("ft_strcapitalize", "medium", TXT,
    "Uma palavra é uma sequência de letras ASCII ou dígitos. Em cada palavra, passe a primeira letra para maiúscula se ela estiver na primeira posição e deixe as letras seguintes minúsculas. Altere e retorne str.",
    "A word is a run of ASCII letters or digits. Uppercase its first character if it is a letter, and lowercase the remaining letters. Change and return str.",
    "char *@(char *str)", FORMATADO,
    [(("sALUT, 42mOTS+oUI-ca",), "Salut, 42mots+Oui-Ca"), (("tEST\tRUA",), "Test\tRua"), (("",), "")],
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
        char escaped[3] = {'\\', hex[c / 16], hex[c % 16]};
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
        "Escreva a memória em linhas de até 16 bytes. Mostre o endereço inicial em hexadecimal, dois bytes hexadecimais por grupo e uma coluna ASCII com pontos para bytes não imprimíveis. Complete a coluna hexadecimal com espaços. Com tamanho zero não escreva nada. Devolva addr. O teste mostra os endereços como deslocamentos a partir de addr, pois o endereço real muda a cada execução.",
        "Display memory in rows of up to 16 bytes. Print the starting address in hexadecimal, hexadecimal bytes in pairs, and an ASCII column with dots for nonprintable bytes. Pad the hexadecimal column with spaces. Print nothing for size zero, and return addr. The examples show offsets from addr because the actual address changes between runs.",
        "void *@(void *addr, unsigned int size)",
        r'''
        unsigned int n=(unsigned int)atoi(argv[2]);
        printf("%016llx\n",(unsigned long long)(uintptr_t)argv[1]); fflush(stdout);
        if (@(argv[1],n)!=argv[1]) return 1;
        ''',
        [((s,str(n)),linhas_memoria((s.encode("ascii")+b"\0")[:n]))
         for s,n in (("Hello\tworld",12),("ABCDEFGHIJKLMNOPQ",17),("nothing",0),("",1))],
        r'''
        unsigned char *bytes;
        unsigned int offset;
        unsigned int count;

        bytes = addr;
        offset = 0;
        while (offset < size)
        {
            count = size - offset;
            if (count > 16)
                count = 16;
            print_address((uintptr_t)&bytes[offset]);
            print_hex_column(&bytes[offset], count);
            print_text_column(&bytes[offset], count);
            offset += count;
        }
        return addr;
        ''''''''',
        auxiliares=r'''''''''
        static void print_address(uintptr_t address)
        {
            char digits[16];
            const char *hex = "0123456789abcdef";
            int i = 15;

            while (i >= 0)
            {
                digits[i] = hex[address % 16];
                address /= 16;
                i--;
            }
            write(1, digits, 16);
            write(1, ": ", 2);
        }

        static void print_hex_column(const unsigned char *bytes, unsigned int count)
        {
            const char *hex = "0123456789abcdef";
            unsigned int i = 0;

            while (i < 16)
            {
                if (i < count)
                {
                    write(1, &hex[bytes[i] / 16], 1);
                    write(1, &hex[bytes[i] % 16], 1);
                }
                else
                    write(1, "  ", 2);
                if (i % 2 == 1)
                    write(1, " ", 1);
                i++;
            }
        }

        static void print_text_column(const unsigned char *bytes, unsigned int count)
        {
            unsigned int i = 0;

            while (i < count)
            {
                if (bytes[i] >= 32 && bytes[i] <= 126)
                    write(1, &bytes[i], 1);
                else
                    write(1, ".", 1);
                i++;
            }
            write(1, "\n", 1);
        }
        ''''''''',
        includes="<unistd.h> <stdint.h>", preludio="#include <stdint.h>", permitidas=("write",))

lista.exercicios["ft_print_memory"] = replace(lista.exercicios["ft_print_memory"], normalizacao="memory-address")
