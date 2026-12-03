#include <unistd.h>

void	mark_spacing(unsigned int n)
{
	while (n > 0)
	{
		write(1, "x", 1);
		n--;
		if (n > 0)
			write(1, "/", 1);
	}
	write(1, "\n", 1);
}
