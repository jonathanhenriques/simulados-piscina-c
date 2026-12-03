int	packing_boxes(int pecas, int capacidade)
{
	int	caixas;

	if (capacidade < 1 || pecas < 0)
		return (-1);
	caixas = pecas / capacidade;
	if (pecas % capacidade != 0)
		caixas++;
	return (caixas);
}
