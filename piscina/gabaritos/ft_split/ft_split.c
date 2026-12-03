#include <stdlib.h>

char	**ft_split(char *str)
{
	unsigned int	segmentos;
	const char		*p;
	char			**lista;
	unsigned int	usados;
	char			*fim;
	unsigned int	len;
	char			*parte;
	unsigned int	i;

	segmentos = 0;
	p = str;
	while (*p)
	{
		if (((((*p) != ' ') && ((*p) != '\t')) && ((*p) != '\n')) && ((((p == str) || (p[-1] == ' ')) || (p[-1] == '\t')) || (p[-1] == '\n')))
			++segmentos;
		++p;
	}
	lista = malloc((segmentos + 1) * (sizeof(*lista)));
	if (!lista)
		return (NULL);
	usados = 0;
	while (*str)
	{
		while ((((*str) == ' ') || ((*str) == '\t')) || ((*str) == '\n'))
			++str;
		fim = str;
		while ((((*fim) && ((*fim) != ' ')) && ((*fim) != '\t')) && ((*fim) != '\n'))
			++fim;
		if (fim == str)
			break ;
		len = (unsigned int)(fim - str);
		parte = malloc(len + 1);
		if (!parte)
		{
			while (usados)
				free(lista[--usados]);
			free(lista);
			return (NULL);
		}
		i = 0;
		while (i < len)
		{
			parte[i] = str[i];
			++i;
		}
		parte[len] = '\0';
		lista[usados++] = parte;
		str = fim;
	}
	lista[usados] = NULL;
	return (lista);
}
