void	ft_strncpy(char *destino, const char *origem, unsigned int largura)
{
	unsigned int	i;

	i = 0;
	while (i < largura && origem[i])
	{
		destino[i] = origem[i];
		i++;
	}
	while (i < largura)
	{
		destino[i] = '.';
		i++;
	}
	destino[i] = '\0';
}
