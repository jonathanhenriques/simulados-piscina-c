int	ft_iterative_factorial(int n)
{
	int	r;
	int	i;

	if (n < 0)
		return (0);
	r = 1;
	i = 1;
	while (i <= n)
	{
		r *= i;
		i += 2;
	}
	return (r);
}
