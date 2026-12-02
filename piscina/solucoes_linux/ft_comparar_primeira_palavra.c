int ft_comparar_primeira_palavra(const char *a, const char *b)
{
    while (*a != '\0' && *a != ' ' && *b != '\0' && *b != ' ') {
        if (*a != *b)
            return 0;
        a++;
        b++;
    }
    return (*a == '\0' || *a == ' ') && (*b == '\0' || *b == ' ');
}
