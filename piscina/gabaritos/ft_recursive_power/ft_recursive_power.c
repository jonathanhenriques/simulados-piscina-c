int	ft_recursive_power(int expoente)
{
	if (expoente < 0)
		return (0);
	if (expoente == 0)
		return (1);
	return (3 * ft_recursive_power(expoente - 1));
}
