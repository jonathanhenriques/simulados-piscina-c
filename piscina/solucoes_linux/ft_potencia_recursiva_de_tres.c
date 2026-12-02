int ft_potencia_recursiva_de_tres(int expoente)
{
    if (expoente < 0)
        return 0;
    if (expoente == 0)
        return 1;
    return 3 * ft_potencia_recursiva_de_tres(expoente - 1);
}
