void	ft_strrepl(char *texto, char antigo, char novo)
{
	while ((*texto) != '\0')
	{
		if ((*texto) == antigo)
			*texto = novo;
		texto++;
	}
}
