static int	primo(int n)
{
	int	i;

	if (n < 2)
		return (0);
	i = 2;
	while (i <= (n / i))
	{
		if ((n % i) == 0)
			return (0);
		++i;
	}
	return (1);
}

int	add_prime_sum(int a, int b)
{
	int	total;
	int	n;

	total = 0;
	if (a < 2)
		n = 2;
	else
		n = a;
	while (n <= b)
	{
		if (primo(n))
			total += n;
		++n;
	}
	return (total);
}
