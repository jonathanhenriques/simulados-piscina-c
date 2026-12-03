int	flag_transition_count(int byte)
{
	int	i;
	int	mudancas;

	i = 0;
	mudancas = 0;
	while (i < 7)
	{
		if ((byte & 1) != ((byte >> 1) & 1))
			mudancas++;
		byte >>= 1;
		i++;
	}
	return (mudancas);
}
