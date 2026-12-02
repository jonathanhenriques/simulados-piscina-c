int ft_maior_soma_janela(const int *v, unsigned int n, unsigned int k)
{
    if (!k || k > n)
        return 0;
    long soma = 0;
    for (unsigned i = 0; i < k; i++)
        soma += v[i];
    long maior = soma;
    for (unsigned i = k; i < n; i++) {
        soma += (long)v[i] - v[i - k];
        if (soma > maior)
            maior = soma;
    }
    return (int)maior;
}
