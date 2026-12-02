unsigned int ft_remover_espacos(char *texto)
{
    unsigned int removidos = 0;
    char *destino = texto;

    while (*texto) {
        if (*texto == ' ')
            removidos++;
        else
            *destino++ = *texto;
        texto++;
    }
    *destino = '\0';
    return removidos;
}
