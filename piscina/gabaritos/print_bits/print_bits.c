#include <unistd.h>

void	print_bits(unsigned char byte)
{
	int		i;
	char	digito;

	i = 7;
	while (i >= 0)
	{
		digito = '0' + ((byte >> i) & 1);
		write(1, &digito, 1);
		--i;
	}
}
