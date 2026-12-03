unsigned int	count_with_filter(const int *v, unsigned int n, int (*aceita)(int))
{
	unsigned int	total;
	unsigned int	i;

	total = 0;
	i = 0;
	while (i < n)
	{
		if (aceita(v[i]))
			total++;
		i++;
	}
	return (total);
}
