void	ft_sort_int_tab(int *v, unsigned int n)
{
	unsigned int	i;
	int				valor;
	unsigned int	j;

	i = 1;
	while (i < n)
	{
		valor = v[i];
		j = i;
		while (j && (v[j - 1] < valor))
		{
			v[j] = v[j - 1];
			--j;
		}
		v[j] = valor;
		++i;
	}
}
