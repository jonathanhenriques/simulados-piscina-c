void ft_limitar_valor(int *valor, int menor, int maior)
{
    if (*valor < menor)
        *valor = menor;
    else if (*valor > maior)
        *valor = maior;
}
