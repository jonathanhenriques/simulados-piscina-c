int	choose_last_top_score(const int *v, int n, int (*pontuar)(int))
{
	int	i;
	int	indice;
	int	melhor;
	int	pontos;

	if (n == 0)
		return (-1);
	indice = 0;
	melhor = pontuar(v[0]);
	i = 1;
	while (i < n)
	{
		pontos = pontuar(v[i]);
		if (pontos >= melhor)
		{
			indice = i;
			melhor = pontos;
		}
		i++;
	}
	return (indice);
}
