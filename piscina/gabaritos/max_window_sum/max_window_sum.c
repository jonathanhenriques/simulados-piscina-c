int	max_window_sum(const int *v, unsigned int n, unsigned int k)
{
	long			soma;
	unsigned int	i;
	long			maior;

	if ((!k) || (k > n))
		return (0);
	soma = 0;
	i = 0;
	while (i < k)
	{
		soma += v[i];
		i++;
	}
	maior = soma;
	i = k;
	while (i < n)
	{
		soma += ((long)v[i]) - v[i - k];
		if (soma > maior)
			maior = soma;
		i++;
	}
	return ((int)maior);
}
