#include <stdlib.h>

int	*make_calibration_steps(int inicio, int passo, int n)
{
	int	*v;
	int	i;

	if (n == 0)
		return (NULL);
	v = malloc((size_t)n * sizeof(*v));
	if (!v)
		return (NULL);
	v[0] = inicio;
	i = 1;
	while (i < n)
	{
		v[i] = v[i - 1] + passo;
		i++;
	}
	return (v);
}
