int	ft_is_prime(int n)
{
	int	i;

	i = 2;
	while (i <= (n / i))
	{
		if ((n % i) == 0)
			return (1);
		i++;
	}
	return (0);
}
