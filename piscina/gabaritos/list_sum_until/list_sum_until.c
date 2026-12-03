#include "item.h"

int	list_sum_until(const struct s_item *inicio, int parada)
{
	int	soma;

	soma = 0;
	while (inicio && (inicio->valor != parada))
	{
		soma += inicio->valor;
		inicio = inicio->proximo;
	}
	return (soma);
}
