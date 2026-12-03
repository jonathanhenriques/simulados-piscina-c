#include <unistd.h>

static int	ler_inteiro(const char *s)
{
	int				negativo;
	unsigned int	n;

	while (((*s) == ' ') || (((*s) >= '\t') && ((*s) <= '\r')))
		s++;
	negativo = (*s) == '-';
	if (((*s) == '-') || ((*s) == '+'))
		s++;
	n = 0;
	while (((*s) >= '0') && ((*s) <= '9'))
	{
		n = (n * 10) + ((*s) - '0');
		s++;
	}
	if (negativo)
		n = 0u - n;
	return ((int)n);
}

int	main(int argc, char **argv)
{
	int		i;
	int		n;
	char	marca;

	i = 1;
	while (i < argc)
	{
		n = ler_inteiro(argv[i]);
		if (n < 0)
			marca = 'N';
		else if (n > 0)
			marca = 'P';
		else
			marca = 'Z';
		write(1, &marca, 1);
		i++;
	}
	write(1, "\n", 1);
	return (0);
}
