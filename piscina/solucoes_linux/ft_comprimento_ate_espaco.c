unsigned int ft_comprimento_ate_espaco(const char *texto)
{
    unsigned int comprimento = 0;

    while (texto[comprimento] && texto[comprimento] != ' ')
        comprimento++;
    return comprimento;
}
