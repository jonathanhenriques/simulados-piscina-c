#include <unistd.h>

void	draw_waypoints(unsigned int n)
{
	unsigned int	i;

	i = 0;
	while (i < n)
	{
		if (i > 0)
			write(1, " ", 1);
		if (i % 2 == 0)
			write(1, "<>", 2);
		else
			write(1, "><", 2);
		i++;
	}
	write(1, "\n", 1);
}
