void	assign_to_boxes(int *pecas, int caixas, int *por_caixa)
{
	*por_caixa = 0;
	if (caixas > 0)
	{
		*por_caixa = *pecas / caixas;
		*pecas %= caixas;
	}
}
