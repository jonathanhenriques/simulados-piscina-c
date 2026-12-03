char	*ft_strcpy(char *destino, const char *origem)
{
	char	*saida;
	char	letra;

	saida = destino;
	while (*origem)
	{
		letra = *(origem++);
		if ((letra >= 'a') && (letra <= 'z'))
			letra = (letra - 'a') + 'A';
		*(saida++) = letra;
	}
	*saida = '\0';
	return (destino);
}
