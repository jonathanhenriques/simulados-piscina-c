#include <unistd.h>

void	draw_stairs(unsigned int n)
{
	unsigned int	linha;
	unsigned int	i;

	linha = 0;
	while (linha < n)
	{
		i = 0;
		while (i <= linha)
		{
			write(1, "*", 1);
			i++;
		}
		write(1, "\n", 1);
		linha++;
	}
}
