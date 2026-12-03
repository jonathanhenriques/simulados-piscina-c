#include <stdlib.h>

char	*copy_without_digits(const char *s)
{
	size_t		n;
	const char	*p;
	char		*saida;
	char		*d;

	n = 0;
	p = s;
	while (*p)
	{
		if (((*p) < '0') || ((*p) > '9'))
			n++;
		p++;
	}
	saida = malloc(n + 1);
	if (!saida)
		return (NULL);
	d = saida;
	while (*s)
	{
		if (((*s) < '0') || ((*s) > '9'))
			*(d++) = *s;
		s++;
	}
	*d = 0;
	return (saida);
}
