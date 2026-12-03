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

unsigned int	pgcd(unsigned int a, unsigned int b, unsigned int c)
{
	return (gcd(gcd(a, b), c));
}
