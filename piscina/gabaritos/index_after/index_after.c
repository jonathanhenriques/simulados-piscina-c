int	index_after(const char *s, unsigned int inicio, char procurado)
{
	unsigned int	i;

	i = 0;
	while (s[i])
	{
		if ((i >= inicio) && (s[i] == procurado))
			return ((int)i);
		i++;
	}
	return (-1);
}
