int	ft_strncmp(const char *a, const char *b, unsigned int n)
{
	unsigned int	i;

	i = 0;
	while (i < n)
	{
		if (a[i] != b[i])
		{
			if (((unsigned char)a[i]) < ((unsigned char)b[i]))
				return (-1);
			return (1);
		}
		if (!a[i])
			break ;
		++i;
	}
	return (0);
}
