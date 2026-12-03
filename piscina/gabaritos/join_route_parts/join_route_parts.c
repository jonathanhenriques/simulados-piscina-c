#include <stddef.h>

void	join_route_parts(char *destino, const char *a, const char *b)
{
	size_t	fim;
	size_t	i;

	fim = 0;
	while (a[fim])
		fim++;
	while (fim > 0 && a[fim - 1] == '/')
		fim--;
	while (*b == '/')
		b++;
	i = 0;
	while (i < fim)
	{
		destino[i] = a[i];
		i++;
	}
	if (i > 0 && *b)
		destino[i++] = '/';
	while (*b)
		destino[i++] = *b++;
	destino[i] = '\0';
}
