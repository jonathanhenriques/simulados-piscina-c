int ft_apagar_tracos(char *s)
{
    int removidos = 0;
    char *destino = s;
    for (; *s; s++) {
        if (*s == '-')
            removidos++;
        else
            *destino++ = *s;
    }
    *destino = 0;
    return removidos;
}
