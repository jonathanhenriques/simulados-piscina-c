static unsigned int	gcd(unsigned int a, unsigned int b)
{
	unsigned int	resto;

	while (b)
	{
		resto = a % b;
		a = b;
		b = resto;
	}
	return (a);
}

unsigned int	lcm(unsigned int a, unsigned int b)
{
	if ((!a) || (!b))
		return (0);
	return ((a / gcd(a, b)) * b);
}
