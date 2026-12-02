unsigned int ft_somar_digitos(unsigned int n)
{
    unsigned total = 0;
    for (; n; n /= 10)
        total += n % 10;
    return total;
}
