static int	ler_base(const char *text, unsigned int base)
{
	int				negativo;
	unsigned int	total;
	unsigned int	digito;

	negativo = (*text) == '-';
	total = 0;
	if ((base < 2) || (base > 16))
		return (0);
	if (((*text) == '+') || ((*text) == '-'))
		++text;
	while (*text)
	{
		if (((*text) >= '0') && ((*text) <= '9'))
			digito = (*text) - '0';
		else if (((*text) >= 'A') && ((*text) <= 'F'))
			digito = ((*text) - 'A') + 10;
		else if (((*text) >= 'a') && ((*text) <= 'f'))
			digito = ((*text) - 'a') + 10;
		else
			break ;
		if (digito >= base)
			break ;
		total = (total * base) + digito;
		++text;
	}
	if (negativo)
		return ((int)(0u - total));
	return ((int)total);
}

int	ft_atoi_base(const char *texto, unsigned int base)
{
	return (ler_base(texto, base));
}
