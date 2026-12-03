int	ft_str_is_numeric(const char *texto)
{
	while (*texto)
	{
		if ((((*texto) < '0') || ((*texto) > '9')) || (((*texto) - '0') % 2))
			return (0);
		texto++;
	}
	return (1);
}
