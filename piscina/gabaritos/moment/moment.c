#include <stdlib.h>

static char	*escrever_natural(char *s, unsigned int n)
{
	if (n >= 10)
		s = escrever_natural(s, n / 10);
	*s = '0' + (n % 10);
	return (s + 1);
}

static char	*formatar(char *out, unsigned int n, const char *sufixo)
{
	char	*destino;

	destino = escrever_natural(out, n);
	while (*sufixo)
	{
		*destino = *sufixo;
		destino++;
		sufixo++;
	}
	*destino = '\0';
	return (out);
}

char	*moment(unsigned int segundos)
{
	char	*out;

	out = malloc(32);
	if (!out)
		return (NULL);
	if (segundos >= 86400)
		return (formatar(out, segundos / 86400, " d antes"));
	if (segundos >= 3600)
		return (formatar(out, segundos / 3600, " h antes"));
	if (segundos >= 60)
		return (formatar(out, segundos / 60, " min antes"));
	return (formatar(out, segundos, " s antes"));
}
