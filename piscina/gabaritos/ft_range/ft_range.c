#include <stdlib.h>

int	*ft_range(int start, int end)
{
	long	diff;
	long	n;
	int		*v;
	int		step;
	long	i;

	diff = ((long)end) - ((long)start);
	if (diff < 0)
		n = (-diff) + 1;
	else
		n = diff + 1;
	v = malloc(((size_t)n) * (sizeof(*v)));
	if (!v)
		return (NULL);
	if (start <= end)
		step = 1;
	else
		step = -1;
	i = 0;
	while (i < n)
	{
		v[i] = (int)(((long)start) + (i * step));
		++i;
	}
	return (v);
}
