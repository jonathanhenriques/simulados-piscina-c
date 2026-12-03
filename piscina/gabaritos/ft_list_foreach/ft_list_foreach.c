#include "nos.h"

void	ft_list_foreach(struct no *inicio, void (*alterar)(int *))
{
	int	aplicar;

	aplicar = 1;
	while (inicio)
	{
		if (aplicar)
			alterar(&inicio->valor);
		aplicar = !aplicar;
		inicio = inicio->seguinte;
	}
}
