int	ft_str_is_uppercase(const char *texto)
{
	if (!(*texto))
		return (0);
	while (*texto)
	{
		if (!((((*texto) >= 'A') && ((*texto) <= 'Z')) || (((*texto) >= '0') && ((*texto) <= '9'))))
			return (0);
		texto++;
	}
	return (1);
}
