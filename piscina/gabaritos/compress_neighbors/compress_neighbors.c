unsigned int	compress_neighbors(char *s)
{
	unsigned int	n;
	unsigned int	i;

	n = 0;
	i = 0;
	while (s[i])
	{
		if ((i == 0) || (s[i] != s[i - 1]))
			s[n++] = s[i];
		i++;
	}
	s[n] = 0;
	return (n);
}
