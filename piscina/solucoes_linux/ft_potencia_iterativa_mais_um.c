int ft_potencia_iterativa_mais_um(int base, int expoente)
{
    if (expoente < 0)
        return 0;
    int r = 1;
    while (expoente--)
        r *= base;
    return r + 1;
}
