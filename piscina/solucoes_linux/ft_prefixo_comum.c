unsigned int ft_prefixo_comum(const char *a, const char *b)
{
    unsigned n = 0;
    while (a[n] && a[n] == b[n])
        n++;
    return n;
}
