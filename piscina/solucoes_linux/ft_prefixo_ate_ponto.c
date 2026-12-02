unsigned int ft_prefixo_ate_ponto(const char *texto)
{
    unsigned int tamanho = 0;

    while (texto[tamanho] && texto[tamanho] != '.')
        tamanho++;
    return tamanho;
}
