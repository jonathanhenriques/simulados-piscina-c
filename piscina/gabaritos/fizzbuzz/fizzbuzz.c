#include <unistd.h>

static void	escrever_natural(unsigned int n)
{
	char	digito;

	if (n >= 10)
		escrever_natural(n / 10);
	digito = '0' + (n % 10);
	write(1, &digito, 1);
}

int	main(void)
{
	unsigned int	i;

	i = 1;
	while (i <= 100)
	{
		if ((i % 3) == 0)
			write(1, "fizz", 4);
		if ((i % 5) == 0)
			write(1, "buzz", 4);
		if ((i % 3) && (i % 5))
			escrever_natural(i);
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
