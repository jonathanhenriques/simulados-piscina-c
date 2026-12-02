unsigned int ft_comprimir_vizinhos(char *s)
{
    unsigned n = 0;
    for (unsigned i = 0; s[i]; i++) {
        if (i == 0 || s[i] != s[i - 1])
            s[n++] = s[i];
    }
    s[n] = 0;
    return n;
}
