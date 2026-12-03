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

static void	escrever_natural(unsigned int n)
{
	char	digito;

	if (n >= 10)
		escrever_natural(n / 10);
	digito = '0' + (n % 10);
	write(1, &digito, 1);
}

static int	fatorar(int n, int *fatores)
{
	int	divisor;
	int	quantidade;

	divisor = 2;
	quantidade = 0;
	while (divisor <= n)
	{
		if ((n % divisor) == 0)
		{
			fatores[quantidade] = divisor;
			quantidade++;
			n /= divisor;
		}
		else
			divisor++;
	}
	return (quantidade);
}

int	main(int argc, char **argv)
{
	int	n;
	int	fatores[32];
	int	quantidade;

	if (argc == 2)
	{
		n = ler_inteiro(argv[1]);
		if (n == 1)
			write(1, "1", 1);
		quantidade = fatorar(n, fatores);
		while (quantidade > 0)
		{
			quantidade--;
			escrever_natural(fatores[quantidade]);
			if (quantidade)
				write(1, "x", 1);
		}
	}
	write(1, "\n", 1);
	return (0);
}
