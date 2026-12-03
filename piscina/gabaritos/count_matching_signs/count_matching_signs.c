#include <unistd.h>

static int	classe_do_sinal(int numero)
{
	return ((numero > 0) - (numero < 0));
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

static void	escrever_natural(unsigned int n)
{
	char	digito;

	if (n >= 10)
		escrever_natural(n / 10);
	digito = '0' + (n % 10);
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
		if (classe_do_sinal(ler_inteiro(argv[i - 1])) == classe_do_sinal(ler_inteiro(argv[i])))
			total++;
		i++;
	}
	escrever_natural(total);
	write(1, "\n", 1);
	return (0);
}
