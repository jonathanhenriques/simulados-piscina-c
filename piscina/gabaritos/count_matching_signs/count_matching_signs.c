#include <unistd.h>

static char	sinal(const char *texto)
{
	char	classe;

	while (*texto == ' ' || (*texto >= '\t' && *texto <= '\r'))
		texto++;
	classe = 'P';
	if (*texto == '-')
		classe = 'N';
	if (*texto == '+' || *texto == '-')
		texto++;
	while (*texto == '0')
		texto++;
	if (*texto >= '1' && *texto <= '9')
		return (classe);
	return ('Z');
}

static void	escrever_natural(unsigned int n)
{
	char	digito;

	if (n >= 10)
		escrever_natural(n / 10);
	digito = '0' + n % 10;
	write(1, &digito, 1);
}

int	main(int argc, char **argv)
{
	unsigned int	total;
	int				i;

	total = 0;
	i = 2;
	while (i < argc)
	{
		if (sinal(argv[i - 1]) == sinal(argv[i]))
			total++;
		i++;
	}
	escrever_natural(total);
	write(1, "\n", 1);
	return (0);
}
