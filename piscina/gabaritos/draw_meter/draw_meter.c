#include <unistd.h>

void	draw_meter(unsigned int n)
{
	write(1, "[", 1);
	while (n > 0)
	{
		write(1, "|", 1);
		n--;
	}
	write(1, "]\n", 2);
}
