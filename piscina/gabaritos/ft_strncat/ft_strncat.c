void	ft_strncat(char *destino, const char *origem, unsigned int limite)
{
	while (*destino)
		destino++;
	while (limite && (*origem))
	{
		if (((*origem) >= '0') && ((*origem) <= '9'))
		{
			*(destino++) = *origem;
			limite--;
		}
		origem++;
	}
	*destino = 0;
}
