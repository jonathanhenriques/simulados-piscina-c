void	ft_strlowcase(char *texto)
{
	while ((*texto) && ((*texto) != '-'))
		texto++;
	while (*texto)
	{
		if (((*texto) >= 'A') && ((*texto) <= 'Z'))
			*texto += 'a' - 'A';
		texto++;
	}
}
