#include <unistd.h>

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

static int	ler_numero(const char **cursor, int *valor)
{
	const char		*s;
	unsigned int	n;
	int				negativo;

	s = *cursor;
	while (((*s) == ' ') || (((*s) >= '\t') && ((*s) <= '\r')))
		s++;
	negativo = (*s) == '-';
	if (((*s) == '-') || ((*s) == '+'))
		s++;
	if (((*s) < '0') || ((*s) > '9'))
		return (0);
	n = 0;
	while (((*s) >= '0') && ((*s) <= '9'))
	{
		n = (n * 10) + ((*s) - '0');
		s++;
	}
	if ((*s) && ((*s) != ','))
		return (0);
	if (negativo)
		n = 0u - n;
	*valor = (int)n;
	*cursor = s;
	return (1);
}

static int	operar(int *a, int b, char op)
{
	if (op == '+')
		*a += b;
	else if (op == '-')
		*a -= b;
	else if (op == '*')
		*a *= b;
	else if ((op == '/') && b)
		*a /= b;
	else if ((op == '%') && b)
		*a %= b;
	else
		return (0);
	return (1);
}

static int	calcular(const char *s, int *pilha, int *n)
{
	int	valor;

	while (1)
	{
		if (ler_numero(&s, &valor))
		{
			if ((*n) == 64)
				return (0);
			pilha[*n] = valor;
			(*n)++;
		}
		else if ((((*n) >= 2) && (*s)) && ((!s[1]) || (s[1] == ',')))
		{
			(*n)--;
			if (!operar(&pilha[(*n) - 1], pilha[*n], *s))
				return (0);
			s++;
		}
		else
			return (0);
		if (!(*s))
			return (1);
		s++;
	}
}

int	main(int argc, char **argv)
{
	int	pilha[64];
	int	n;

	n = 0;
	if (((argc == 2) && calcular(argv[1], pilha, &n)) && (n == 1))
	{
		escrever_inteiro(pilha[0]);
		write(1, "\n", 1);
	}
	else
		write(1, "erro\n", 5);
	return (0);
}
