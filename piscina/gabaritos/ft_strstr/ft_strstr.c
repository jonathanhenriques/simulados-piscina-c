int	ft_strstr(const char *texto, const char *busca)
{
	int	i;
	int	j;

	if (!(*busca))
		return (0);
	i = 0;
	while (texto[i])
	{
		j = 0;
		while (busca[j] && (texto[i + j] == busca[j]))
			++j;
		if (!busca[j])
			return (i);
		++i;
	}
	return (-1);
}
