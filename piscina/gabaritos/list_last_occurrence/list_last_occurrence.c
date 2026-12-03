#include "item.h"

int	list_last_occurrence(const struct s_item *inicio, int valor)
{
	int	i;
	int	ultimo;

	i = 0;
	ultimo = -1;
	while (inicio)
	{
		if (inicio->valor == valor)
			ultimo = i;
		inicio = inicio->proximo;
		i++;
	}
	return (ultimo);
}
