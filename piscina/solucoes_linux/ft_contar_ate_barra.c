unsigned int ft_contar_ate_barra(const char *texto)
{
    unsigned int total = 0;

    while (texto[total] != '\0' && texto[total] != '/')
        total++;
    return total;
}
