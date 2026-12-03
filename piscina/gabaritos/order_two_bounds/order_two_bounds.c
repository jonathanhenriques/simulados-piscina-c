int	order_two_bounds(int *inicio, int *fim)
{
	int	temporario;

	if (*inicio <= *fim)
		return (0);
	temporario = *inicio;
	*inicio = *fim;
	*fim = temporario;
	return (1);
}
