int ft_raiz_inteira_inferior(int n)
{
    if (n < 0)
        return -1;
    int i = 1;
    while (i <= n / i)
        i++;
    return i - 1;
}
