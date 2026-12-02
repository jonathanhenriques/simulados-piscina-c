unsigned int ft_contar_imprimiveis(const char *texto)
{
    unsigned n = 0;
    for (; *texto; texto++)
        n += *texto >= 32 && *texto <= 126;
    return n;
}
