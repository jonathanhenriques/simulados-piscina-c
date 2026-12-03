void	ft_rev_int_tab(int *v, unsigned int n)
{
	unsigned int	i;
	unsigned int	j;
	int				tmp;

	i = n / 2;
	j = n;
	while ((i < j) && (i < (--j)))
	{
		tmp = v[i];
		v[i++] = v[j];
		v[j] = tmp;
	}
}
