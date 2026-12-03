void	ft_ultimate_div_mod(int *valor, int *divisor)
{
	int	n;
	int	d;

	n = *valor;
	d = *divisor;
	*valor = n / d;
	*divisor = n % d;
}
