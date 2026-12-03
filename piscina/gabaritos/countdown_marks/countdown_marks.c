#include <unistd.h>

void	countdown_marks(unsigned int n)
{
	unsigned int	i;

	while (n > 0)
	{
		i = n;
		while (i > 0)
		{
			write(1, ".", 1);
			i--;
		}
		write(1, "\n", 1);
		n--;
	}
}
