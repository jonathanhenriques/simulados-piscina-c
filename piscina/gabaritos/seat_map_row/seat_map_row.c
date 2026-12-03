#include <unistd.h>

void	seat_map_row(unsigned int n, unsigned int bloqueado)
{
	unsigned int	i;

	i = 0;
	while (i < n)
	{
		if (i == bloqueado)
			write(1, "#", 1);
		else
			write(1, ".", 1);
		i++;
	}
	write(1, "\n", 1);
}
