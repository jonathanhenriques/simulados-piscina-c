int	ft_str_is_uppercase(const char *texto)
{
	char	c;

	if (!*texto)
		return (0);
	while (*texto)
	{
		c = *texto;
		if (!(c >= 'A' && c <= 'Z') && !(c >= '0' && c <= '9'))
			return (0);
		texto++;
	}
	return (1);
}
