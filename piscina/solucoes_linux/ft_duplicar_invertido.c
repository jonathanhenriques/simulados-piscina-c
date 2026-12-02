#include <stdlib.h>

char *ft_duplicar_invertido(const char *s)
{
    size_t n = 0;
    while (s[n])
        n++;
    char *r = malloc(n + 1);
    if (!r)
        return NULL;
    for (size_t i = 0; i < n; i++)
        r[i] = s[n - i - 1];
    r[n] = 0;
    return r;
}
