void	shift_array_left(int *v, unsigned int n, unsigned int k)
{
	unsigned int	i;
	int				primeiro;
	unsigned int	j;

	if (!n)
		return ;
	k %= n;
	i = 0;
	while (i < k)
	{
		primeiro = v[0];
		j = 1;
		while (j < n)
		{
			v[j - 1] = v[j];
			j++;
		}
		v[n - 1] = primeiro;
		i++;
	}
}
