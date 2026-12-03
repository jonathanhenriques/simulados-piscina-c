unsigned int	sum_digits(unsigned int n)
{
	unsigned int	total;

	total = 0;
	while (n)
	{
		total += n % 10;
		n /= 10;
	}
	return (total);
}
