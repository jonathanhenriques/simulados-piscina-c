#include "ramo.h"

int	count_left_only_nodes(const struct s_ramo *raiz)
{
	int	total;

	if (!raiz)
		return (0);
	total = 0;
	if (raiz->esquerda && !raiz->direita)
		total = 1;
	total += count_left_only_nodes(raiz->esquerda);
	total += count_left_only_nodes(raiz->direita);
	return (total);
}
