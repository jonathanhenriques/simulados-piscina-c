#include "ramo.h"

static int	somar(const struct s_ramo *no, int par)
{
	int	soma;

	if (!no)
		return (0);
	soma = 0;
	if (par)
		soma = no->valor;
	soma += somar(no->esquerda, !par);
	soma += somar(no->direita, !par);
	return (soma);
}

int	tree_even_depth_sum(const struct s_ramo *raiz)
{
	return (somar(raiz, 1));
}
