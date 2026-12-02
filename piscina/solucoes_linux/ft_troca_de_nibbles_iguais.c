unsigned int ft_troca_de_nibbles_iguais(unsigned char octeto)
{
    unsigned mascara = (octeto ^ (octeto >> 4)) & 15, total = 0;
    for (unsigned j = 0; j < 4; j++)
        total += ((mascara >> j) & 1) == 0;
    return total;
}
