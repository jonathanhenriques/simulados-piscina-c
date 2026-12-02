unsigned int ft_contar_palavras(const char *s)
{
    unsigned total = 0;
    int em_palavra = 0;
    while (*s) {
        int letra = *s != ' ' && *s != '\t';
        if (letra && !em_palavra)
            total++;
        em_palavra = letra;
        s++;
    }
    return total;
}
