void	ft_rev_int_tab(int *v, unsigned int n)
{
	unsigned int	inicio;
	unsigned int	fim;
	int				tmp;

	if (n < 2)
		return ;
	inicio = n / 2;
	fim = n - 1;
	while (inicio < fim)
	{
		tmp = v[inicio];
		v[inicio] = v[fim];
		v[fim] = tmp;
		inicio++;
		fim--;
	}
}
