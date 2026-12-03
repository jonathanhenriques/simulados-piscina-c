static int	contar(const char *texto)
{
	int	n;

	n = 0;
	while (*texto)
	{
		if (*texto >= '0' && *texto <= '9')
			n++;
		texto++;
	}
	return (n);
}

int	compare_digit_counts(const char *a, const char *b)
{
	int	primeiro;
	int	segundo;

	primeiro = contar(a);
	segundo = contar(b);
	if (primeiro < segundo)
		return (-1);
	if (primeiro > segundo)
		return (1);
	return (0);
}
