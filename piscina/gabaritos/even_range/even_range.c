#include <stdlib.h>

int	*even_range(int a, int b, int *tamanho)
{
	long long	inicio;
	int			*vetor;
	int			i;

	*tamanho = 0;
	inicio = a;
	if (a % 2 != 0)
		inicio++;
	if (inicio > b)
		return (NULL);
	i = (b - inicio) / 2 + 1;
	vetor = malloc((size_t)i * sizeof(*vetor));
	if (!vetor)
		return (NULL);
	*tamanho = i;
	i = 0;
	while (i < *tamanho)
	{
		vetor[i] = inicio + 2LL * i;
		i++;
	}
	return (vetor);
}
