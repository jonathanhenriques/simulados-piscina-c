#include "fila.h"

void	list_swap_neighbor_values(struct s_fila *inicio)
{
	int	temporario;

	while (inicio && inicio->seguinte)
	{
		temporario = inicio->valor;
		inicio->valor = inicio->seguinte->valor;
		inicio->seguinte->valor = temporario;
		inicio = inicio->seguinte->seguinte;
	}
}
