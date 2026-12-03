#include <stddef.h>

void	trim_tag_edges(char *texto)
{
	char	*inicio;
	size_t	fim;
	size_t	i;

	inicio = texto;
	while (*inicio == '#')
		inicio++;
	fim = 0;
	while (inicio[fim])
		fim++;
	while (fim > 0 && inicio[fim - 1] == '#')
		fim--;
	i = 0;
	while (i < fim)
	{
		texto[i] = inicio[i];
		i++;
	}
	texto[i] = '\0';
}
