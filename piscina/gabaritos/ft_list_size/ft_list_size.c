#include "nos.h"

unsigned int	ft_list_size(const struct no *inicio)
{
	unsigned int	n;

	n = 0;
	while (inicio && inicio->valor)
	{
		++n;
		inicio = inicio->seguinte;
	}
	return (n);
}
