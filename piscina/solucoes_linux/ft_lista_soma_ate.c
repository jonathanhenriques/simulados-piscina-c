#include "ft_item.h"

int ft_lista_soma_ate(const struct s_item *inicio, int parada)
{
    int soma = 0;
    for (; inicio && inicio->valor != parada; inicio = inicio->proximo)
        soma += inicio->valor;
    return soma;
}
