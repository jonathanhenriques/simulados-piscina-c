void	ft_strncpy(char *destino, const char *origem, unsigned int largura)
{
	while (largura--)
	{
		if (*origem)
			*(destino++) = *(origem++);
		else
			*(destino++) = '.';
	}
	*destino = 0;
}
