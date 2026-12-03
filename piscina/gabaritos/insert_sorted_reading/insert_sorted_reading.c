int	insert_sorted_reading(int *v, int n, int capacidade, int valor)
{
	int	posicao;
	int	i;

	if (n >= capacidade)
		return (n);
	posicao = 0;
	while (posicao < n && v[posicao] < valor)
		posicao++;
	if (posicao < n && v[posicao] == valor)
		return (n);
	i = n;
	while (i > posicao)
	{
		v[i] = v[i - 1];
		i--;
	}
	v[posicao] = valor;
	return (n + 1);
}
