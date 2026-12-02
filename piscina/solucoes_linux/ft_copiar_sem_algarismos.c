#include <stdlib.h>

char *ft_copiar_sem_algarismos(const char *s)
{
    size_t n = 0;
    for (const char *p = s; *p; p++)
        if (*p < '0' || *p > '9')
            n++;
    char *saida = malloc(n + 1);
    if (!saida)
        return NULL;
    char *d = saida;
    for (; *s; s++)
        if (*s < '0' || *s > '9')
            *d++ = *s;
    *d = 0;
    return saida;
}
