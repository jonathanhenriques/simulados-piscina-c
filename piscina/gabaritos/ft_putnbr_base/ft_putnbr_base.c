#include <unistd.h>

void	ft_putnbr_base(int n, const char *alfabeto)
{
	unsigned int	base;
	char			c;
	unsigned int	j;
	unsigned int	valor;
	char			out[32];
	unsigned int	len;

	base = 0;
	while (alfabeto[base])
	{
		c = alfabeto[base];
		j = 0;
		while ((j < base) && (alfabeto[j] != c))
			++j;
		if (((((base == 32) || (j != base)) || (c == ' ')) || (c == '+')) || (c == '-'))
		{
			write(1, "?", 1);
			return ;
		}
		++base;
	}
	if (base < 2)
	{
		write(1, "?", 1);
		return ;
	}
	if (n < 0)
		valor = 0u - ((unsigned int)n);
	else
		valor = (unsigned int)n;
	len = 0;
	if (n < 0)
		write(1, "-", 1);
	while (1)
	{
		out[len++] = alfabeto[valor % base];
		valor /= base;
		if (!valor)
			break ;
	}
	while (len)
		write(1, &out[--len], 1);
}
