int	rising_run_length(const int *v, int n)
{
	int	i;
	int	atual;
	int	melhor;

	if (n == 0)
		return (0);
	i = 1;
	atual = 1;
	melhor = 1;
	while (i < n)
	{
		if (v[i] > v[i - 1])
			atual++;
		else
			atual = 1;
		if (atual > melhor)
			melhor = atual;
		i++;
	}
	return (melhor);
}
