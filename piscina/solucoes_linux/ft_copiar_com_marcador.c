unsigned int ft_copiar_com_marcador(char *destino, const char *origem, unsigned int capacidade)
{
    unsigned n = 0;
    while (origem[n])
        n++;
    if (capacidade) {
        unsigned i = 0;
        while (i < n && i + 1 < capacidade) {
            destino[i] = origem[i];
            i++;
        }
        if (i && i < n)
            destino[i - 1] = '~';
        destino[i] = 0;
    }
    return n;
}
