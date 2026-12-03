#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*inicio;
	const char	*fim;

	if (argc == 2)
	{
		inicio = argv[1];
		fim = inicio;
		while ((*fim) != '\0')
			fim++;
		while (fim != inicio)
		{
			fim--;
			write(1, fim, 1);
		}
	}
	write(1, "\n", 1);
	return (0);
}
