unsigned int ft_tamanho_ate_traco(const char *texto)
{
    unsigned int tamanho = 0;

    while (texto[tamanho] != '\0' && texto[tamanho] != '-')
        tamanho++;
    return tamanho;
}
