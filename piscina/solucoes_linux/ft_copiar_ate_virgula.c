void ft_copiar_ate_virgula(char *destino, const char *origem)
{
    while (*origem != '\0' && *origem != ',') {
        *destino = *origem;
        destino++;
        origem++;
    }
    *destino = '\0';
}
