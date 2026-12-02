int ft_maiusculas_ou_digitos(const char *texto)
{
    if (!*texto)
        return 0;
    for (; *texto; texto++)
        if (!((*texto >= 'A' && *texto <= 'Z') || (*texto >= '0' && *texto <= '9')))
            return 0;
    return 1;
}
