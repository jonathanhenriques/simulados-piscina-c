#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*fim;

	if ((argc == 2) && (*argv[1]))
	{
		fim = argv[1];
		while (fim[1])
			fim++;
		write(1, argv[1], 1);
		write(1, ":", 1);
		write(1, fim, 1);
	}
	write(1, "\n", 1);
	return (0);
}
