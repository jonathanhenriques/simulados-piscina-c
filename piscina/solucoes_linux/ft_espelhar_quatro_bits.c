unsigned char ft_espelhar_quatro_bits(unsigned char valor)
{
    unsigned char espelho = 0;
    int bits = 0;

    while (bits < 4) {
        espelho = (espelho << 1) | (valor & 1);
        valor >>= 1;
        bits++;
    }
    return espelho;
}
