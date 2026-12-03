int	ft_str_is_printable(const char *texto)
{
	while (*texto)
	{
		if (*texto < '!' || *texto > '~')
			return (0);
		texto++;
	}
	return (1);
}
