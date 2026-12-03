int	apply_until_limit(int *v, int n, int limite, int (*ajustar)(int))
{
	int	i;
	int	resultado;

	i = 0;
	while (i < n)
	{
		resultado = ajustar(v[i]);
		if (resultado > limite)
			return (i);
		v[i] = resultado;
		i++;
	}
	return (i);
}
