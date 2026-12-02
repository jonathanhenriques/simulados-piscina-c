int ft_digito_final(const char *s)
{
    int ultimo = -1;
    for (; *s; s++)
        if (*s >= '0' && *s <= '9')
            ultimo = *s - '0';
    return ultimo;
}
