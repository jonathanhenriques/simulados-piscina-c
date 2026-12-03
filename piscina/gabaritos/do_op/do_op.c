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

static void	escrever_inteiro(long long n)
{
	char	digito;

	if (n < 0)
	{
		write(1, "-", 1);
		n = -n;
	}
	if (n >= 10)
		escrever_inteiro(n / 10);
	digito = '0' + (n % 10);
	write(1, &digito, 1);
}

static int	iguais(const char *a, const char *b)
{
	while ((*a) && ((*a) == (*b)))
	{
		a++;
		b++;
	}
	return ((*a) == (*b));
}

static int	calcular(int a, int b, const char *op, int *r)
{
	if (iguais(op, "soma"))
		*r = a + b;
	else if (iguais(op, "sub"))
		*r = a - b;
	else if (iguais(op, "mult"))
		*r = a * b;
	else if (b && iguais(op, "div"))
		*r = a / b;
	else if (b && iguais(op, "resto"))
		*r = a % b;
	else
		return (0);
	return (1);
}

int	main(int argc, char **argv)
{
	int	resultado;

	if ((argc == 4) && calcular(ler_inteiro(argv[1]), ler_inteiro(argv[3]), argv[2], &resultado))
	{
		escrever_inteiro(resultado);
		write(1, "\n", 1);
	}
	else
		write(1, "erro\n", 5);
	return (0);
}
