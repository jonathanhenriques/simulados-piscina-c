int ft_minusculas_ou_espacos(const char *texto)
{
    for (; *texto; texto++)
        if ((*texto < 'a' || *texto > 'z') && *texto != ' ')
            return 0;
    return 1;
}
