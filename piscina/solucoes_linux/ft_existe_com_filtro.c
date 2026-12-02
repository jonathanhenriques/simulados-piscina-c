int ft_existe_com_filtro(const int *valores, unsigned int n, int (*aceita)(int))
{
    unsigned int i = 0;

    while (i < n) {
        if (aceita(valores[i]))
            return 1;
        i++;
    }
    return 0;
}
