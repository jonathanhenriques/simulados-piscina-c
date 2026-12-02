#include <limits.h>
#include <stdlib.h>

int *ft_faixa_par(int a, int b, int *tamanho)
{
    *tamanho = 0;
    long primeiro = a;
    if (primeiro % 2)
        primeiro++;
    if (primeiro > b)
        return NULL;
    long n = ((long)b - primeiro) / 2 + 1;
    if (n > INT_MAX)
        return NULL;
    int *v = malloc(sizeof(*v) * (size_t)n);
    if (!v)
        return NULL;
    for (long i = 0; i < n; i++)
        v[i] = (int)(primeiro + i * 2);
    *tamanho = (int)n;
    return v;
}
