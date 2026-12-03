int	ft_str_is_lowercase(const char *texto)
{
	while (*texto)
	{
		if (*texto != ' ' && (*texto < 'a' || *texto > 'z'))
			return (0);
		texto++;
	}
	return (1);
}
