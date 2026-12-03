#include <stdlib.h>

char	*ft_strjoin(unsigned int n, const char *const *textos, char separador)
{
	unsigned int	len;
	unsigned int	i;
	const char		*p;
	char			*r;
	unsigned int	pos;

	if (n)
		len = 2 + (n - 1);
	else
		len = 2 + 0;
	i = 0;
	while (i < n)
	{
		p = textos[i];
		while (*p)
		{
			++len;
			++p;
		}
		++i;
	}
	r = malloc(len + 1);
	if (!r)
		return (NULL);
	pos = 0;
	r[pos++] = '[';
	i = 0;
	while (i < n)
	{
		if (i)
			r[pos++] = separador;
		p = textos[i];
		while (*p)
		{
			r[pos++] = *p;
			++p;
		}
		++i;
	}
	r[pos++] = ']';
	r[pos] = '\0';
	return (r);
}
