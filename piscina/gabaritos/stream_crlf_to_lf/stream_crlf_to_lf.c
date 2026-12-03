#include <unistd.h>

int	main(void)
{
	char	byte;
	int		cr_pendente;

	cr_pendente = 0;
	while (read(0, &byte, 1) == 1)
	{
		if (cr_pendente && byte != '\n')
			write(1, "\r", 1);
		cr_pendente = byte == '\r';
		if (!cr_pendente)
			write(1, &byte, 1);
	}
	if (cr_pendente)
		write(1, "\r", 1);
	return (0);
}
