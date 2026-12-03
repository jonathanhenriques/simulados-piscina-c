int	ft_strpbrk(const char *texto, const char *conjunto)
{
	int			i;
	const char	*p;

	i = 0;
	while (texto[i])
	{
		p = conjunto;
		while ((*p) && ((*p) != texto[i]))
			++p;
		if (*p)
			return (i);
		++i;
	}
	return (-1);
}
