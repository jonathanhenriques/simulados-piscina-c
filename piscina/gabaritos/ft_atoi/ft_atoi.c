int	ft_atoi(const char *str)
{
	int			sinal;
	long long	numero;

	while (*str == ' ' || (*str >= '\t' && *str <= '\r'))
		str++;
	sinal = 1;
	if (*str == '-')
		sinal = -1;
	if (*str == '+' || *str == '-')
		str++;
	numero = 0;
	while (*str >= '0' && *str <= '9')
	{
		numero = numero * 10 + (*str - '0');
		str++;
	}
	return (numero * sinal);
}
