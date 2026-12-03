int	second_distinct(const int *v, unsigned int n, int *saida)
{
	int				maior;
	int				segundo;
	int				tem;
	unsigned int	i;

	if (!n)
		return (0);
	maior = v[0];
	segundo = 0;
	tem = 0;
	i = 1;
	while (i < n)
	{
		if (v[i] > maior)
			maior = v[i];
		i++;
	}
	i = 0;
	while (i < n)
	{
		if ((v[i] != maior) && ((!tem) || (v[i] > segundo)))
		{
			tem = 1;
			segundo = v[i];
		}
		i++;
	}
	if (tem)
		*saida = segundo;
	return (tem);
}
