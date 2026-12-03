#include <unistd.h>

void	print_locker_labels(unsigned int n)
{
	unsigned int	i;
	char			rotulo[2];

	rotulo[0] = 'L';
	i = 1;
	while (i <= n)
	{
		if (i > 1)
			write(1, " ", 1);
		rotulo[1] = '0' + i;
		write(1, rotulo, 2);
		i++;
	}
	write(1, "\n", 1);
}
