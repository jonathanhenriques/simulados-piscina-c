#include <stdlib.h>
#include "fila.h"

int	remove_negative_prefix(struct s_fila **inicio)
{
	struct s_fila	*removido;
	int				total;

	total = 0;
	while (*inicio && (*inicio)->valor < 0)
	{
		removido = *inicio;
		*inicio = removido->seguinte;
		free(removido);
		total++;
	}
	return (total);
}
