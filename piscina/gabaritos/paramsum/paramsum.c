#include <unistd.h>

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
	int	total;
	int	i;

	total = 0;
	i = 1;
	while (i < argc)
	{
		total += (*argv[i]) != '\0';
		++i;
	}
	escrever_natural(total);
	write(1, "\n", 1);
	return (0);
}
