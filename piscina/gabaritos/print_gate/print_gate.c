#include <unistd.h>

void	print_gate(unsigned int n)
{
	unsigned int	i;

	i = 0;
	while (i < n)
	{
		write(1, ">", 1);
		i++;
	}
	write(1, "|", 1);
	while (i > 0)
	{
		write(1, "<", 1);
		i--;
	}
	write(1, "\n", 1);
}
