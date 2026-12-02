int ft_produto_dos_pares_recursivo(int n)
{
    if (n < 0)
        return 0;
    if (n < 2)
        return 1;
    if (n % 2)
        n--;
    return n * ft_produto_dos_pares_recursivo(n - 2);
}
