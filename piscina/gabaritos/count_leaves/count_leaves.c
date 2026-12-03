#include "arvore.h"

unsigned int	count_leaves(const struct s_no *raiz)
{
	if (!raiz)
		return (0);
	if ((!raiz->esquerda) && (!raiz->direita))
		return (1);
	return (count_leaves(raiz->esquerda) + count_leaves(raiz->direita));
}
