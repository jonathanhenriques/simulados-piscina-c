int	ft_atoi(const char *str)
{
	int		sinal;
	long	n;

	while (((*str) == ' ') || (((*str) >= 9) && ((*str) <= 13)))
		str++;
	sinal = 1;
	if (((*str) == '+') || ((*str) == '-'))
	{
		if ((*str) == '-')
			sinal = -1;
		str++;
	}
	n = 0;
	while (((*str) >= '0') && ((*str) <= '9'))
		n = ((n * 10) + (*(str++))) - '0';
	return ((int)(n * sinal));
}
