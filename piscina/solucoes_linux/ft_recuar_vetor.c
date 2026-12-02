void ft_recuar_vetor(int *v, unsigned int n, unsigned int k)
{
    if (!n)
        return;
    k %= n;
    for (unsigned i = 0; i < k; i++) {
        int primeiro = v[0];
        for (unsigned j = 1; j < n; j++)
            v[j - 1] = v[j];
        v[n - 1] = primeiro;
    }
}
