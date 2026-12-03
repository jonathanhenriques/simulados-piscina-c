#include <stdlib.h>
#include "nos.h"

void	ft_list_remove_if(struct no **inicio, int a, int b)
{
	struct no	*atual;

	while (*inicio)
	{
		atual = *inicio;
		if ((atual->valor >= a) && (atual->valor <= b))
		{
			*inicio = atual->seguinte;
			free(atual);
		}
		else
			inicio = &atual->seguinte;
	}
}
