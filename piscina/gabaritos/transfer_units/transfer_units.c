int	transfer_units(int *origem, int *destino, int capacidade, int pedido)
{
	int	livre;

	livre = capacidade - *destino;
	if (livre <= 0)
		return (0);
	if (pedido > livre)
		pedido = livre;
	if (pedido > *origem)
		pedido = *origem;
	*origem -= pedido;
	*destino += pedido;
	return (pedido);
}
