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

int	ft_find_next_prime(int n)
{
	if (n < 1)
		n = 2;
	else
		n = n + 1;
	while (!primo(n))
		++n;
	return (n);
}
