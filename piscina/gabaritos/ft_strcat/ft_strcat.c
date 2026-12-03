void	ft_strcat(char *destino, const char *origem)
{
	char	*inicio;

	inicio = destino;
	while (*destino)
		destino++;
	if (destino != inicio && *origem)
	{
		*destino = '-';
		destino++;
	}
	while (*origem)
	{
		*destino = *origem;
		destino++;
		origem++;
	}
	*destino = '\0';
}
