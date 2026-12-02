int ft_produto_dos_impares(int n)
{
    if (n < 0)
        return 0;
    int r = 1;
    for (int i = 1; i <= n; i += 2)
        r *= i;
    return r;
}
