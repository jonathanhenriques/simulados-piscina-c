int ft_mascarar_digitos(char *s)
{
    int total = 0;
    for (; *s; s++)
        if (*s >= '0' && *s <= '9') {
            *s = '#';
            total++;
        }
    return total;
}
