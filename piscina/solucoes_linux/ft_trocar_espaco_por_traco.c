void ft_trocar_espaco_por_traco(char *texto)
{
    while (*texto != '\0') {
        if (*texto == ' ')
            *texto = '-';
        texto++;
    }
}
