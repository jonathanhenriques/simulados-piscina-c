#include "fila.h"

int	list_first_descent(const struct s_fila *inicio)
{
	int	i;

	i = 1;
	while (inicio && inicio->seguinte)
	{
		if (inicio->seguinte->valor < inicio->valor)
			return (i);
		inicio = inicio->seguinte;
		i++;
	}
	return (-1);
}
