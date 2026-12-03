#include <unistd.h>

void	ft_putnbr(int valor)
{
	long long	numero;
	long long	divisor;
	char		digito;

	numero = valor;
	if (numero < 0)
	{
		write(1, "-", 1);
		numero = -numero;
	}
	else
		write(1, "+", 1);
	divisor = 1;
	while (numero / divisor >= 10)
		divisor *= 10;
	while (divisor > 0)
	{
		digito = '0' + (numero / divisor) % 10;
		write(1, &digito, 1);
		divisor /= 10;
	}
}
