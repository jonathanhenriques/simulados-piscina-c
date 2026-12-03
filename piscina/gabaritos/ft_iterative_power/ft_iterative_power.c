int	ft_iterative_power(int base, int expoente)
{
	int	r;

	if (expoente < 0)
		return (0);
	r = 1;
	while (expoente--)
		r *= base;
	return (r + 1);
}
