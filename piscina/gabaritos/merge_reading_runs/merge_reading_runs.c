#include <stdlib.h>

int	*merge_reading_runs(const int *a, int na, const int *b, int nb)
{
	int	*saida;
	int	i;
	int	j;

	if (na == 0 && nb == 0)
		return (NULL);
	saida = malloc(((size_t)na + nb) * sizeof(*saida));
	if (!saida)
		return (NULL);
	i = 0;
	j = 0;
	while (i < na || j < nb)
	{
		if (i < na && (j == nb || a[i] <= b[j]))
		{
			saida[i + j] = a[i];
			i++;
		}
		else
		{
			saida[i + j] = b[j];
			j++;
		}
	}
	return (saida);
}
