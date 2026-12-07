from .base import Lista42

lista = Lista42("C03")
TXT = "strings ponteiros classicas"

for nome, limitada in (("ft_strcmp", False), ("ft_strncmp", True)):
    extra = ", unsigned int n" if limitada else ""
    argv = ", atoi(argv[3])" if limitada else ""
    pt = "Compare as cadeias lexicograficamente como bytes sem sinal. Retorne um valor negativo, zero ou positivo conforme s1 seja menor, igual ou maior."
    en = "Compare the strings lexicographically as unsigned bytes. Return a negative value, zero, or a positive value according as s1 sorts before, equals, or follows s2."
    if limitada:
        pt += " Compare no máximo n bytes."
        en += " Compare no more than n bytes."
    casos = [(("rio", "ria"), "1"), (("a", "ab"), "-1"), (("bb", "bb"), "0")]
    if limitada:
        casos = [(args + ("3",), res) for args, res in casos] + [(("ab", "ac", "1"), "0"), (("b", "a", "0"), "0")]
    limite = "n && " if limitada else ""
    passo = "\n    n--;" if limitada else ""
    fim = "if (!n)\n    return 0;\n" if limitada else ""
    lista.f(nome, "medium", TXT, pt, en,
        f"int @(char *s1, char *s2{extra})",
        f'int res = @(argv[1], argv[2]{argv}); printf("%d", (res > 0) - (res < 0));',
        casos, f"while ({limite}*s1 && *s1 == *s2)\n{{\n    s1++;\n    s2++;{passo}\n}}\n{fim}return (unsigned char)*s1 - (unsigned char)*s2;")

for nome, limitada in (("ft_strcat", False), ("ft_strncat", True)):
    pt = "Anexe src ao final de dest e retorne dest. Grave o terminador após a concatenação."
    en = "Append src to dest and return dest. Write the terminator after the concatenated bytes."
    if limitada:
        pt += " Anexe no máximo nb bytes de src, antes do terminador."
        en += " Append at most nb bytes from src before terminating."
    extra = ", unsigned int nb" if limitada else ""
    argv = ", atoi(argv[3])" if limitada else ""
    teste = f'char dest[64]; strcpy(dest, argv[1]); if (@(dest, argv[2]{argv}) != dest) return 1; fputs(dest, stdout);'
    casos = [(("rio", "mar"), "riomar"), (("", "lua"), "lua"), (("sol", ""), "sol")]
    if limitada:
        casos = [(("rio", "mar", "2"), "rioma"), (("rio", "mar", "0"), "rio"), (("", "sol", "7"), "sol")]
    limite = "nb && " if limitada else ""
    passo = "\n    nb--;" if limitada else ""
    lista.f(nome, "medium", TXT, pt, en, f"char *@(char *dest, char *src{extra})", teste, casos,
        f"char *p = dest;\nwhile (*p)\n    p++;\nwhile ({limite}*src)\n{{\n    *p++ = *src++;{passo}\n}}\n*p = 0;\nreturn dest;")

lista.f("ft_strstr", "medium", TXT,
    "Retorne um ponteiro para a primeira ocorrência de to_find em str, ou NULL se não houver. Com to_find vazio, retorne str. "
    "O teste mostra a posição apontada, contando a partir de zero, ou NULL.",
    "Return a pointer to the first occurrence of to_find in str, or NULL if absent. For an empty to_find, return str. "
    "The grader shows the zero-based position pointed to, or NULL.",
    "char *@(char *str, char *to_find)",
    r'char *r = @(argv[1], argv[2]); if (!r) puts("NULL"); else printf("%td\n", r - argv[1]);',
    [(("ababa", "ba"), "1\n"), (("abc", "d"), "NULL\n"), (("abc", ""), "0\n"), (("", ""), "0\n"), (("", "a"), "NULL\n")],
    """
    if (!*to_find)
        return str;
    while (*str)
    {
        unsigned int i = 0;
        while (to_find[i] && str[i] && str[i] == to_find[i])
            i++;
        if (!to_find[i])
            return str;
        str++;
    }
    return 0;
    """)
lista.f("ft_strlcat", "hard", TXT,
    "Acrescente src ao trecho existente em dest dentro dos primeiros size bytes, reservando um byte para o terminador. Retorne o comprimento de src mais o comprimento inicial de dest limitado a size. Se não houver terminador de dest nos primeiros size bytes, não altere o vetor.",
    "Append src within the first size bytes of dest, reserving space for one null byte. Return the source length plus the initial destination length capped at size. If dest has no null byte within size, leave it unchanged.",
    "unsigned int @(char *dest, char *src, unsigned int size)",
    'char dest[64]; strcpy(dest, argv[1]); unsigned int r = @(dest, argv[2], atoi(argv[3])); printf("%u|%s", r, dest);',
    [(("sol", "lua", "6"), "6|sollu"), (("sol", "lua", "2"), "5|sol"),
     (("sol", "lua", "0"), "3|sol"), (("", "a", "3"), "1|a"), (("a", "", "3"), "1|a")],
    """
    unsigned int dest_len = 0;
    unsigned int src_len = 0;
    while (dest_len < size && dest[dest_len])
        dest_len++;
    while (src[src_len])
        src_len++;
    if (dest_len < size)
    {
        unsigned int i = 0;
        while (i < src_len && dest_len + i + 1 < size)
        {
            dest[dest_len + i] = src[i];
            i++;
        }
        dest[dest_len + i] = 0;
    }
    return dest_len + src_len;
    """)
