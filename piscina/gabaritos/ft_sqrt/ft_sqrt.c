int	ft_sqrt(int n)
{
	int	i;

	if (n < 0)
		return (-1);
	i = 1;
	while (i <= (n / i))
		i++;
	return (i - 1);
}
