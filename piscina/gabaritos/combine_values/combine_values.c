int	combine_values(const int *v, unsigned int n, int inicial, int (*operar)(int, int))
{
	unsigned int	i;

	i = 0;
	while (i < n)
	{
		inicial = operar(inicial, v[i]);
		i++;
	}
	return (inicial);
}
