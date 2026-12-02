void ft_juntar_so_digitos(char *destino, const char *origem, unsigned int limite)
{
    while (*destino)
        destino++;
    while (limite && *origem) {
        if (*origem >= '0' && *origem <= '9') {
            *destino++ = *origem;
            limite--;
        }
        origem++;
    }
    *destino = 0;
}
