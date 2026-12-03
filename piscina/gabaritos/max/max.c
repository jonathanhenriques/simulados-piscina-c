int	max(const int *v, unsigned int n)
{
	int				best;
	unsigned int	i;

	if (!n)
		return (0);
	best = v[0];
	i = 1;
	while (i < n)
	{
		if (v[i] > best)
			best = v[i];
		++i;
	}
	return (best);
}
