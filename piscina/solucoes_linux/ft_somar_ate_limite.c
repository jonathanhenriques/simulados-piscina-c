unsigned int ft_somar_ate_limite(unsigned int passo, unsigned int limite)
{
    unsigned total = 0;
    for (unsigned i = 1; i <= limite / passo; i++)
        total += i * passo;
    return total;
}
