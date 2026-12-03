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

static void	escrever_inteiro(int n)
{
	unsigned int	valor;

	valor = (unsigned int)n;
	if (n < 0)
	{
		write(1, "-", 1);
		valor = 0u - valor;
	}
	escrever_natural(valor);
}

int	main(int argc, char **argv)
{
	int	n;
	int	i;

	if (argc != 2)
		write(1, "\n", 1);
	else
	{
		n = ler_inteiro(argv[1]);
		i = 2;
		while (i <= 8)
		{
			escrever_inteiro(i);
			write(1, " x ", 3);
			escrever_inteiro(n);
			write(1, " = ", 3);
			escrever_inteiro(i * n);
			write(1, "\n", 1);
			i += 2;
		}
	}
	return (0);
}
