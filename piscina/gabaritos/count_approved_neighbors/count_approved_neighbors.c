int	count_approved_neighbors(const int *v, int n, int (*aprovar)(int, int))
{
	int	i;
	int	total;

	i = 1;
	total = 0;
	while (i < n)
	{
		if (aprovar(v[i - 1], v[i]))
			total++;
		i++;
	}
	return (total);
}
