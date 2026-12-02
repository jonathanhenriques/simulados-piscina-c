#include "ft_arvore.h"

int ft_somar_arvore(const struct s_no *raiz)
{
    if (!raiz)
        return 0;
    return raiz->valor + ft_somar_arvore(raiz->esquerda) + ft_somar_arvore(raiz->direita);
}
