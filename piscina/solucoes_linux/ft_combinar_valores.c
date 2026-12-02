int ft_combinar_valores(const int *v, unsigned int n, int inicial, int (*operar)(int, int))
{
    for (unsigned i = 0; i < n; i++)
        inicial = operar(inicial, v[i]);
    return inicial;
}
