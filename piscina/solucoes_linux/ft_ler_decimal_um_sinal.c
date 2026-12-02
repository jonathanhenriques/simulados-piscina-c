int ft_ler_decimal_um_sinal(const char *texto)
{
    while (*texto == ' ' || *texto == 9)
        texto++;
    int sinal = 1;
    if (*texto == '+' || *texto == '-') {
        if (*texto == '-')
            sinal = -1;
        texto++;
    }
    long n = 0;
    while (*texto >= '0' && *texto <= '9')
        n = n * 10 + *texto++ - '0';
    return (int)(n * sinal);
}
