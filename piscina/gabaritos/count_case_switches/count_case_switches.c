unsigned int	count_case_switches(const char *s)
{
	unsigned int	total;
	int				anterior;
	int				caixa;

	total = 0;
	anterior = 0;
	while (*s)
	{
		if (((*s) >= 'A') && ((*s) <= 'Z'))
			caixa = 1;
		else if (((*s) >= 'a') && ((*s) <= 'z'))
			caixa = 2;
		else
			caixa = 0;
		if ((anterior && caixa) && (anterior != caixa))
			total++;
		anterior = caixa;
		s++;
	}
	return (total);
}
