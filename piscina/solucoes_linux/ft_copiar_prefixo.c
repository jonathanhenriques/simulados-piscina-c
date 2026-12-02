#include <stdlib.h>

char *ft_copiar_prefixo(const char *texto, unsigned int limite)
{
    size_t quantidade = 0;
    char *copia;

    while (quantidade < limite && texto[quantidade])
        quantidade++;
    copia = malloc(quantidade + 1);
    if (!copia)
        return NULL;
    for (size_t i = 0; i < quantidade; i++)
        copia[i] = texto[i];
    copia[quantidade] = '\0';
    return copia;
}
