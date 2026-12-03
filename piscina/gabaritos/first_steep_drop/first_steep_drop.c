int	first_steep_drop(const int *v, int n, int limite)
{
	int			i;
	long long	diferenca;

	i = 1;
	while (i < n)
	{
		diferenca = (long long)v[i - 1] - v[i];
		if (diferenca > limite)
			return (i);
		i++;
	}
	return (-1);
}
