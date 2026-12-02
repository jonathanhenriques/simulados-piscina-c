void ft_juntar_com_hifen(char *destino, const char *origem)
{
    int precisa_hifen = *destino && *origem;

    while (*destino)
        destino++;
    if (precisa_hifen)
        *destino++ = '-';
    while (*origem)
        *destino++ = *origem++;
    *destino = '\0';
}
