unsigned int ft_contar_com_filtro(const int *v, unsigned int n, int (*aceita)(int))
{
    unsigned total = 0;
    for (unsigned i = 0; i < n; i++)
        if (aceita(v[i]))
            total++;
    return total;
}
