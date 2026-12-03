#include <stdlib.h>

static int	ler_base(const char *text, unsigned int base)
{
	int				negativo;
	unsigned int	total;
	unsigned int	digito;

	negativo = (*text) == '-';
	total = 0;
	if ((base < 2) || (base > 16))
		return (0);
	if (((*text) == '+') || ((*text) == '-'))
		++text;
	while (*text)
	{
		if (((*text) >= '0') && ((*text) <= '9'))
			digito = (*text) - '0';
		else if (((*text) >= 'A') && ((*text) <= 'F'))
			digito = ((*text) - 'A') + 10;
		else if (((*text) >= 'a') && ((*text) <= 'f'))
			digito = ((*text) - 'a') + 10;
		else
			break ;
		if (digito >= base)
			break ;
		total = (total * base) + digito;
		++text;
	}
	if (negativo)
		return ((int)(0u - total));
	return ((int)total);
}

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

char	*ft_convert_base(const char *texto, unsigned int origem, unsigned int destino)
{
	int	n;

	if ((origem < 2) || (origem > 16))
		return (NULL);
	n = ler_base(texto, origem);
	if (n < 0)
		return (formatar(n, destino, '-'));
	return (formatar(n, destino, 0));
}
