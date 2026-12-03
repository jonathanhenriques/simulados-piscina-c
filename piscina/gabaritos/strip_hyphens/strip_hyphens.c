int	strip_hyphens(char *s)
{
	int		removidos;
	char	*destino;

	removidos = 0;
	destino = s;
	while (*s)
	{
		if ((*s) == '-')
			removidos++;
		else
			*(destino++) = *s;
		s++;
	}
	*destino = 0;
	return (removidos);
}
