#include <unistd.h>

void	print_tally(unsigned int n)
{
	unsigned int	i;

	i = 0;
	while (i < n)
	{
		if (i % 5 == 4)
			write(1, "/", 1);
		else
			write(1, "|", 1);
		i++;
	}
	write(1, "\n", 1);
}
