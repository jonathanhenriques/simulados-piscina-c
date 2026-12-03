#include <stdlib.h>

int	*allocate_zip_sums(const int *a, const int *b, int n)
{
	int	*saida;
	int	i;

	if (n == 0)
		return (NULL);
	saida = malloc((size_t)n * sizeof(*saida));
	if (!saida)
		return (NULL);
	i = 0;
	while (i < n)
	{
		saida[i] = a[i] + b[i];
		i++;
	}
	return (saida);
}
