#include <unistd.h>

void	ft_print_reverse_alphabet(void)
{
	char	c;

	c = 'Z';
	while (c >= 'A')
	{
		write(1, &c, 1);
		c--;
	}
}
