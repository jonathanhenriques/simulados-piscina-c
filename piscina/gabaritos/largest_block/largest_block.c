unsigned int	largest_block(const char *s)
{
	unsigned int	atual;
	unsigned int	maior;
	char			anterior;

	atual = 0;
	maior = 0;
	anterior = 0;
	while (*s)
	{
		if ((*s) == anterior)
			atual = atual + 1;
		else
			atual = 1;
		anterior = *s;
		if (atual > maior)
			maior = atual;
		s++;
	}
	return (maior);
}
