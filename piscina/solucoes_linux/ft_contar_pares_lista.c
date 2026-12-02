#include "ft_item.h"

unsigned int ft_contar_pares_lista(const struct s_item *inicio)
{
    unsigned total = 0;
    for (; inicio; inicio = inicio->proximo)
        if (inicio->valor % 2 == 0)
            total++;
    return total;
}
