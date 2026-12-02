int ft_so_digitos_pares(const char *texto)
{
    for (; *texto; texto++)
        if (*texto < '0' || *texto > '9' || (*texto - '0') % 2)
            return 0;
    return 1;
}
