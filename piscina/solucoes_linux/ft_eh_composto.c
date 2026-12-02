int ft_eh_composto(int n)
{
    for (int i = 2; i <= n / i; i++)
        if (n % i == 0)
            return 1;
    return 0;
}
