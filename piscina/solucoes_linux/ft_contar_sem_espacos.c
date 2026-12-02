unsigned int ft_contar_sem_espacos(const char *texto)
{
    unsigned int total = 0;

    while (*texto != '\0') {
        if (*texto != ' ')
            total++;
        texto++;
    }
    return total;
}
