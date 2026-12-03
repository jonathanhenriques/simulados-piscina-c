#include <unistd.h>

void	ft_putnbr(int valor)
{
	unsigned int	n;
	char			buf[16];
	int				i;
	char			c;

	if (valor < 0)
		n = 0u - ((unsigned int)valor);
	else
		n = (unsigned int)valor;
	i = 0;
	while (1)
	{
		buf[i++] = '0' + (n % 10);
		n /= 10;
		if (!n)
			break ;
	}
	if (valor < 0)
		c = '-';
	else
		c = '+';
	write(1, &c, 1);
	while (i)
		write(1, &buf[--i], 1);
}
