int	ft_fibonacci(int indice)
{
	int	a;
	int	b;
	int	t;

	if (indice < 0)
		return (-1);
	a = 2;
	b = 3;
	while (indice--)
	{
		t = a;
		a = b;
		b += t;
	}
	return (a);
}
