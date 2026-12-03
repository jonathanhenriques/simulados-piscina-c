#include <unistd.h>

static int	ler_inteiro(const char *texto)
{
	int			sinal;
	long long	numero;

	while (*texto == ' ' || (*texto >= '\t' && *texto <= '\r'))
		texto++;
	sinal = 1;
	if (*texto == '-')
		sinal = -1;
	if (*texto == '+' || *texto == '-')
		texto++;
	numero = 0;
	while (*texto >= '0' && *texto <= '9')
	{
		numero = 10 * numero + (*texto - '0');
		texto++;
	}
	return (numero * sinal);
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
	digito = '0' + n % 10;
	write(1, &digito, 1);
}

int	main(int argc, char **argv)
{
	int	n;
	int	i;

	if (argc != 2)
	{
		write(1, "\n", 1);
		return (0);
	}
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
	return (0);
}
