int	ft_str_is_lowercase(const char *texto)
{
	while (*texto)
	{
		if ((((*texto) < 'a') || ((*texto) > 'z')) && ((*texto) != ' '))
			return (0);
		texto++;
	}
	return (1);
}
