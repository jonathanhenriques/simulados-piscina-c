#include "arvore.h"

int	sum_tree(const struct s_no *raiz)
{
	if (!raiz)
		return (0);
	return ((raiz->valor + sum_tree(raiz->esquerda)) + sum_tree(raiz->direita));
}
