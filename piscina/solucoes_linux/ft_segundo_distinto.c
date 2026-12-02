int ft_segundo_distinto(const int *v, unsigned int n, int *saida)
{
    if (!n)
        return 0;
    int maior = v[0], segundo = 0, tem = 0;
    for (unsigned i = 1; i < n; i++)
        if (v[i] > maior)
            maior = v[i];
    for (unsigned i = 0; i < n; i++)
        if (v[i] != maior && (!tem || v[i] > segundo)) {
            tem = 1;
            segundo = v[i];
        }
    if (tem)
        *saida = segundo;
    return tem;
}
