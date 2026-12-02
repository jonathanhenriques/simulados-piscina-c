unsigned int ft_bits_em_comum(unsigned char a, unsigned char b)
{
    unsigned iguais = a & b, total = 0;
    for (; iguais; iguais >>= 1)
        total += iguais & 1;
    return total;
}
