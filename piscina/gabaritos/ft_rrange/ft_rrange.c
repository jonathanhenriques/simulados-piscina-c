#include <stdlib.h>

int	*ft_rrange(int baixo, int alto, unsigned int *tamanho)
{
	unsigned int	count;
	int				*result;
	unsigned int	i;

	*tamanho = 0;
	if (alto < baixo)
		return (NULL);
	count = (((unsigned int)(alto - baixo)) / 2) + 1;
	result = malloc(count * (sizeof(*result)));
	if (!result)
		return (NULL);
	i = 0;
	while (i < count)
	{
		result[i] = alto - (2 * ((int)i));
		++i;
	}
	*tamanho = count;
	return (result);
}
