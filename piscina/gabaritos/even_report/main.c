#include "par.h"
#include <unistd.h>

static void	escrever_decimal(unsigned int valor)
{
	char	digito;

	if (valor >= 10)
		escrever_decimal(valor / 10);
	digito = '0' + (valor % 10);
	write(1, &digito, 1);
}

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
	unsigned int	total;
	int				i;

	total = 0;
	i = 1;
	while (i < argc)
	{
		total += eh_par(ler_inteiro(argv[i]));
		i++;
	}
	escrever_decimal(total);
	write(1, "\n", 1);
	return (0);
}
