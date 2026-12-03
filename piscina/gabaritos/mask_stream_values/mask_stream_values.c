#include <unistd.h>

int	main(void)
{
	char	byte;
	int		valor;

	valor = 0;
	while (read(0, &byte, 1) == 1)
	{
		if (byte == '\n')
			valor = 0;
		else if (byte == '=')
			valor = 1;
		else if (valor && byte >= '0' && byte <= '9')
			byte = 'x';
		write(1, &byte, 1);
	}
	return (0);
}
