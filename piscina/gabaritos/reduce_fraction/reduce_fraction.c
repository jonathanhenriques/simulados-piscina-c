void	reduce_fraction(int *numerador, int *denominador)
{
	int	a;
	int	b;
	int	resto;

	if ((*numerador) < 0)
		a = -(*numerador);
	else
		a = *numerador;
	if ((*denominador) < 0)
		b = -(*denominador);
	else
		b = *denominador;
	while (b)
	{
		resto = a % b;
		a = b;
		b = resto;
	}
	if ((*denominador) < 0)
		a = -a;
	*numerador /= a;
	*denominador /= a;
}
