#include <unistd.h>

int	main(void)
{
	char	byte;

	while (read(0, &byte, 1) == 1 && byte != ';')
		write(1, &byte, 1);
	return (0);
}
