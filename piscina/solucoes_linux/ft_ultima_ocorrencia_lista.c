#include "ft_item.h"

int ft_ultima_ocorrencia_lista(const struct s_item *inicio, int valor)
{
    int i = 0, ultimo = -1;
    for (; inicio; inicio = inicio->proximo, i++)
        if (inicio->valor == valor)
            ultimo = i;
    return ultimo;
}
