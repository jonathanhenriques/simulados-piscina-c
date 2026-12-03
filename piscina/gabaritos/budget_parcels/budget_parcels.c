int	budget_parcels(int saldo)
{
	int	lote;
	int	n;

	lote = 2;
	n = 0;
	while (saldo >= lote)
	{
		saldo -= lote;
		lote += 2;
		n++;
	}
	return (n);
}
