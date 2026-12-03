int	ft_strspn(const char *texto, const char *conjunto)
{
	int			i;
	const char	*p;

	i = 0;
	while (texto[i])
	{
		if (texto[i] == ' ')
			return (i);
		p = conjunto;
		while ((*p) && ((*p) != texto[i]))
			++p;
		if (!(*p))
			return (i);
		++i;
	}
	return (i);
}
