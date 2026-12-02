char *ft_copiar_em_maiusculas(char *destino, const char *origem)
{
    char *saida = destino;

    while (*origem) {
        char letra = *origem++;

        if (letra >= 'a' && letra <= 'z')
            letra = letra - 'a' + 'A';
        *saida++ = letra;
    }
    *saida = '\0';
    return destino;
}
