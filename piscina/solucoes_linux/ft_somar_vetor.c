int ft_somar_vetor(const int *valores, unsigned int n)
{
    unsigned int i = 0;
    int soma = 0;

    while (i < n) {
        soma += valores[i];
        i++;
    }
    return soma;
}
