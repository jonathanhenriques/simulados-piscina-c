#include <unistd.h>

int	main(void)
{
	char	byte;
	int		inicio;

	inicio = 1;
	while (read(0, &byte, 1) == 1)
	{
		if (inicio)
			write(1, ">", 1);
		write(1, &byte, 1);
		inicio = byte == '\n';
	}
	return (0);
}
