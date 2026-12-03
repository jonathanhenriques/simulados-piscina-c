int	join_pairs_in_place(int *v, int n, int (*juntar)(int, int))
{
	int	i;
	int	destino;

	i = 0;
	destino = 0;
	while (i + 1 < n)
	{
		v[destino] = juntar(v[i], v[i + 1]);
		destino++;
		i += 2;
	}
	if (i < n)
	{
		v[destino] = v[i];
		destino++;
	}
	return (destino);
}
