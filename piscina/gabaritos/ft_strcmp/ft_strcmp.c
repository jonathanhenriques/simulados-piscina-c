static unsigned char	minuscula(unsigned char c)
{
	if (c >= 'A' && c <= 'Z')
		return (c + 'a' - 'A');
	return (c);
}

int	ft_strcmp(const char *a, const char *b)
{
	int	diferenca;

	while (*a && minuscula(*a) == minuscula(*b))
	{
		a++;
		b++;
	}
	diferenca = minuscula(*a) - minuscula(*b);
	if (diferenca < 0)
		return (-1);
	if (diferenca > 0)
		return (1);
	return (0);
}
