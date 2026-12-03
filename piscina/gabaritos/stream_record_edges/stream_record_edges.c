#include <unistd.h>

static void	terminar_linha(char primeiro, char ultimo)
{
	if (primeiro != '\0')
	{
		write(1, &primeiro, 1);
		write(1, ":", 1);
		write(1, &ultimo, 1);
	}
	write(1, "\n", 1);
}

int	main(void)
{
	char	byte;
	char	primeiro;
	char	ultimo;

	primeiro = '\0';
	ultimo = '\0';
	while (read(0, &byte, 1) == 1)
	{
		if (byte == '\n')
		{
			terminar_linha(primeiro, ultimo);
			primeiro = '\0';
		}
		else
		{
			if (primeiro == '\0')
				primeiro = byte;
			ultimo = byte;
		}
	}
	if (primeiro != '\0')
		terminar_linha(primeiro, ultimo);
	return (0);
}
