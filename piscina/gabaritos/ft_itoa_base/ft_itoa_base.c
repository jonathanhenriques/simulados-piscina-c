#include <stdlib.h>

static char	*formatar(int n, unsigned int base, char sinal)
{
	char			inverse[32];
	unsigned int	magnitude;
	unsigned int	usados;
	const char		*digitos;
	char			*out;
	unsigned int	pos;

	if (n < 0)
		magnitude = 0u - ((unsigned int)n);
	else
		magnitude = (unsigned int)n;
	usados = 0;
	digitos = "0123456789ABCDEF";
	if ((base < 2) || (base > 16))
		return (NULL);
	while (1)
	{
		inverse[usados++] = digitos[magnitude % base];
		magnitude /= base;
		if (!magnitude)
			break ;
	}
	out = malloc((usados + (sinal != 0)) + 1);
	if (!out)
		return (NULL);
	pos = 0;
	if (sinal)
		out[pos++] = sinal;
	while (usados)
		out[pos++] = inverse[--usados];
	out[pos] = '\0';
	return (out);
}

char	*ft_itoa_base(int n, unsigned int base)
{
	if (n < 0)
		return (formatar(n, base, '-'));
	return (formatar(n, base, 0));
}
