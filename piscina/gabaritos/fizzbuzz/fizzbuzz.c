#include <unistd.h>

static void	escrever_ate_99(int n)
{
	char	digito;

	if (n >= 10)
	{
		digito = '0' + n / 10;
		write(1, &digito, 1);
	}
	digito = '0' + n % 10;
	write(1, &digito, 1);
	write(1, "\n", 1);
}

int	main(void)
{
	int	n;

	n = 1;
	while (n <= 100)
	{
		if (n % 15 == 0)
			write(1, "fizzbuzz\n", 9);
		else if (n % 3 == 0)
			write(1, "fizz\n", 5);
		else if (n % 5 == 0)
			write(1, "buzz\n", 5);
		else
			escrever_ate_99(n);
		n++;
	}
	return (0);
}
