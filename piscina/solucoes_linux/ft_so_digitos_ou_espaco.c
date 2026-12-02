int ft_so_digitos_ou_espaco(const char *texto)
{
    while (*texto != '\0') {
        if (*texto != ' ' && (*texto < '0' || *texto > '9'))
            return 0;
        texto++;
    }
    return 1;
}
