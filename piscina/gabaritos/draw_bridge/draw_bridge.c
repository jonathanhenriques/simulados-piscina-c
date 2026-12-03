#include <unistd.h>

void	draw_bridge(unsigned int n)
{
	if (n > 0)
		write(1, "+", 1);
	while (n > 2)
	{
		write(1, "=", 1);
		n--;
	}
	if (n == 2)
		write(1, "+", 1);
	write(1, "\n", 1);
}
