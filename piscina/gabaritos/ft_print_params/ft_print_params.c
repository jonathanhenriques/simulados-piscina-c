#include <unistd.h>

int	main(int argc, char **argv)
{
	int			indice;
	const char	*texto;

	indice = 1;
	while (indice < argc)
	{
		texto = argv[indice];
		write(1, "> ", 2);
		while (*texto)
			write(1, texto++, 1);
		write(1, "\n", 1);
		indice++;
	}
	return (0);
}
