#include <stdlib.h>

int	ft_ultimate_range(int **resultado, int a, int b)
{
	int	n;
	int	*v;
	int	i;

	*resultado = NULL;
	if (a > b)
		return (0);
	n = (b - a) + 1;
	v = malloc(((unsigned int)n) * (sizeof(*v)));
	if (!v)
		return (-1);
	i = 0;
	while (i < n)
	{
		v[i] = a + i;
		++i;
	}
	*resultado = v;
	return (n);
}
