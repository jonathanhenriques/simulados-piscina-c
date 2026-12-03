int	find_first_state(const int *v, int n, int (*aceita)(int))
{
	int	i;

	i = 0;
	while (i < n)
	{
		if (aceita(v[i]))
			return (i);
		i++;
	}
	return (-1);
}
