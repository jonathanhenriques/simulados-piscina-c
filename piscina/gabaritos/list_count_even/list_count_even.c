#include "item.h"

unsigned int	list_count_even(const struct s_item *inicio)
{
	unsigned int	total;

	total = 0;
	while (inicio)
	{
		if ((inicio->valor % 2) == 0)
			total++;
		inicio = inicio->proximo;
	}
	return (total);
}
