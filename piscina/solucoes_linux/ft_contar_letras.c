unsigned int ft_contar_letras(const char *texto)
{
    unsigned int total = 0;

    while (*texto != '\0') {
        if ((*texto >= 'A' && *texto <= 'Z') || (*texto >= 'a' && *texto <= 'z'))
            total++;
        texto++;
    }
    return total;
}
