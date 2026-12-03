#include <unistd.h>

static size_t	comprimento(const char *s)
{
	size_t	n;

	n = 0;
	while (s[n])
		n++;
	return (n);
}

static void	multiplicar(const char *a, const char *b, int *produto)
{
	int	i;
	int	j;
	int	na;
	int	nb;

	na = (int)comprimento(a);
	nb = (int)comprimento(b);
	i = 0;
	while (i < (na + nb))
	{
		produto[i] = 0;
		i++;
	}
	i = 0;
	while (i < na)
	{
		j = 0;
		while (j < nb)
		{
			produto[i + j] += (a[(na - i) - 1] - '0') * (b[(nb - j) - 1] - '0');
			j++;
		}
		i++;
	}
}

static int	transportar(int *produto, int len)
{
	int	i;

	i = 0;
	while (i < (len - 1))
	{
		produto[i + 1] += produto[i] / 10;
		produto[i] %= 10;
		i++;
	}
	while ((len > 1) && (!produto[len - 1]))
		len--;
	return (len);
}

static void	mostrar(int *produto, int len, int negativo)
{
	int		i;
	char	digito;

	if (negativo && ((len > 1) || produto[0]))
		write(1, "-", 1);
	i = len - 1;
	while (i >= 0)
	{
		if ((i != (len - 1)) && (((i + 1) % 3) == 0))
			write(1, "_", 1);
		digito = '0' + produto[i];
		write(1, &digito, 1);
		i--;
	}
}

int	main(int argc, char **argv)
{
	const char	*a;
	const char	*b;
	int			negativo;
	int			produto[4000];
	int			len;

	if (argc == 3)
	{
		a = argv[1];
		b = argv[2];
		negativo = ((*a) == '-') != ((*b) == '-');
		a += (*a) == '-';
		b += (*b) == '-';
		len = (int)(comprimento(a) + comprimento(b));
		multiplicar(a, b, produto);
		len = transportar(produto, len);
		mostrar(produto, len, negativo);
	}
	write(1, "\n", 1);
	return (0);
}
