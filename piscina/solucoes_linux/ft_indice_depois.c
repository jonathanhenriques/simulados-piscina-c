int ft_indice_depois(const char *s, unsigned int inicio, char procurado)
{
    unsigned i = 0;
    for (; s[i]; i++)
        if (i >= inicio && s[i] == procurado)
            return (int)i;
    return -1;
}
