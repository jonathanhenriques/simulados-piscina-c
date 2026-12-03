#include <stdlib.h>

int	ft_ultimate_range(int **resultado, int a, int b)
{
	int	n;
	int	i;

	*resultado = NULL;
	if (a > b)
		return (0);
	n = b - a + 1;
	*resultado = malloc(n * sizeof(int));
	if (!*resultado)
		return (-1);
	i = 0;
	while (i < n)
	{
		(*resultado)[i] = a + i;
		i++;
	}
	return (n);
}
