int	compact_zero_tail(int *v, int n)
{
	int	i;
	int	gravados;

	i = 0;
	gravados = 0;
	while (i < n)
	{
		if (v[i] != 0)
		{
			v[gravados] = v[i];
			gravados++;
		}
		i++;
	}
	i = gravados;
	while (i < n)
	{
		v[i] = 0;
		i++;
	}
	return (gravados);
}
