#include "ft_arvore.h"

unsigned int ft_contar_folhas(const struct s_no *raiz)
{
    if (!raiz)
        return 0;
    if (!raiz->esquerda && !raiz->direita)
        return 1;
    return ft_contar_folhas(raiz->esquerda) + ft_contar_folhas(raiz->direita);
}
