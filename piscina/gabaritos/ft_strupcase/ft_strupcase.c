void	ft_strupcase(char *texto)
{
	while ((*texto) && ((*texto) != '.'))
	{
		if (((*texto) >= 'a') && ((*texto) <= 'z'))
			*texto += 'A' - 'a';
		texto++;
	}
}
