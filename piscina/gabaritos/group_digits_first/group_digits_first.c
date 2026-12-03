#include <stddef.h>

void	group_digits_first(char *texto)
{
	size_t	destino;
	size_t	i;
	size_t	j;
	char	digito;

	destino = 0;
	i = 0;
	while (texto[i])
	{
		if (texto[i] >= '0' && texto[i] <= '9')
		{
			digito = texto[i];
			j = i;
			while (j > destino)
			{
				texto[j] = texto[j - 1];
				j--;
			}
			texto[destino] = digito;
			destino++;
		}
		i++;
	}
}
