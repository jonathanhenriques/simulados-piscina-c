int	ft_str_is_alpha(const char *texto)
{
	char	c;

	if (!*texto)
		return (0);
	while (*texto)
	{
		c = *texto;
		if (c != '-' && !(c >= 'a' && c <= 'z') && !(c >= 'A' && c <= 'Z'))
			return (0);
		texto++;
	}
	return (1);
}
