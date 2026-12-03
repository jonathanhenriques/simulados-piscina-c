#include <stdlib.h>

char	*clone_text_core(const char *texto)
{
	size_t	tamanho;
	size_t	i;
	char	*copia;

	tamanho = 0;
	while (texto[tamanho])
		tamanho++;
	if (tamanho >= 2)
		tamanho -= 2;
	else
		tamanho = 0;
	copia = malloc(tamanho + 1);
	if (!copia)
		return (NULL);
	i = 0;
	while (i < tamanho)
	{
		copia[i] = texto[i + 1];
		i++;
	}
	copia[i] = '\0';
	return (copia);
}
