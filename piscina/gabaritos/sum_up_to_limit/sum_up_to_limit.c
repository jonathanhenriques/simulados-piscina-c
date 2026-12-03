unsigned int	sum_up_to_limit(unsigned int passo, unsigned int limite)
{
	unsigned int	total;
	unsigned int	i;

	total = 0;
	i = 1;
	while (i <= (limite / passo))
	{
		total += i * passo;
		i++;
	}
	return (total);
}
