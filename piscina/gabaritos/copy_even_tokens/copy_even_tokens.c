#include <stdlib.h>

static size_t	comprimento(const char *texto)
{
	size_t	n;

	n = 0;
	while (texto[n] && texto[n] != ':')
		n++;
	return (n);
}

static size_t	contar(const char *texto)
{
	size_t	total;
	size_t	n;

	total = 0;
	while (*texto)
	{
		n = comprimento(texto);
		if (n > 0 && n % 2 == 0)
			total++;
		texto += n;
		if (*texto == ':')
			texto++;
	}
	return (total);
}

static char	*copiar(const char *texto, size_t n)
{
	char	*saida;
	size_t	i;

	saida = malloc(n + 1);
	if (!saida)
		return (NULL);
	i = 0;
	while (i < n)
	{
		saida[i] = texto[i];
		i++;
	}
	saida[n] = '\0';
	return (saida);
}

static void	liberar(char **vetor, size_t n)
{
	while (n > 0)
	{
		n--;
		free(vetor[n]);
	}
	free(vetor);
}

char	**copy_even_tokens(const char *texto)
{
	char	**vetor;
	size_t	i;
	size_t	n;

	vetor = malloc((contar(texto) + 1) * sizeof(*vetor));
	if (!vetor)
		return (NULL);
	i = 0;
	while (*texto)
	{
		n = comprimento(texto);
		if (n > 0 && n % 2 == 0)
		{
			vetor[i] = copiar(texto, n);
			if (!vetor[i])
			{
				liberar(vetor, i);
				return (NULL);
			}
			i++;
		}
		texto += n;
		if (*texto == ':')
			texto++;
	}
	vetor[i] = NULL;
	return (vetor);
}
