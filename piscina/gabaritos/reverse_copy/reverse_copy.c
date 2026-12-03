#include <stdlib.h>

char	*reverse_copy(const char *s)
{
	size_t	n;
	char	*r;
	size_t	i;

	n = 0;
	while (s[n])
		n++;
	r = malloc(n + 1);
	if (!r)
		return (NULL);
	i = 0;
	while (i < n)
	{
		r[i] = s[(n - i) - 1];
		i++;
	}
	r[n] = 0;
	return (r);
}
