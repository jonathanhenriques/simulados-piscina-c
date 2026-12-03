#include <unistd.h>

void	print_double_band(unsigned int n)
{
	unsigned int	i;

	i = 0;
	while (i < n)
	{
		write(1, ".", 1);
		i++;
	}
	write(1, "\n", 1);
	i = 0;
	while (i < n)
	{
		write(1, "-", 1);
		i++;
	}
	write(1, "\n", 1);
}
