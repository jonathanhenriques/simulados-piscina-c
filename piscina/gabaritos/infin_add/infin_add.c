#include <unistd.h>

static size_t	comprimento(const char *s)
{
	size_t	n;

	n = 0;
	while (s[n])
		n++;
	return (n);
}

static int	somar_coluna(char **numeros, size_t *fins, int resto)
{
	int	i;

	i = 0;
	while (i < 3)
	{
		if (fins[i])
		{
			fins[i]--;
			resto += numeros[i][fins[i]] - '0';
		}
		i++;
	}
	return (resto);
}

static void	somar(char **numeros)
{
	size_t	fins[3];
	char	resultado[2002];
	size_t	n;
	int		resto;

	fins[0] = comprimento(numeros[0]);
	fins[1] = comprimento(numeros[1]);
	fins[2] = comprimento(numeros[2]);
	n = 0;
	resto = 0;
	while (((fins[0] || fins[1]) || fins[2]) || resto)
	{
		resto = somar_coluna(numeros, fins, resto);
		resultado[n] = '0' + (resto % 10);
		resto /= 10;
		n++;
	}
	while ((n > 1) && (resultado[n - 1] == '0'))
		n--;
	while (n)
	{
		n--;
		write(1, &resultado[n], 1);
	}
}

int	main(int argc, char **argv)
{
	if (argc == 4)
		somar(argv + 1);
	write(1, "\n", 1);
	return (0);
}
