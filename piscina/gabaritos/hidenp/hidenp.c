#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*buscar;
	char	*p;

	if (argc != 3)
	{
		write(1, "\n", 1);
		return (0);
	}
	buscar = argv[1];
	p = argv[2];
	while ((*buscar) && (*p))
	{
		if ((*buscar) == (*p))
			++buscar;
		++p;
	}
	if (*buscar)
		write(1, "NAO\n", 4);
	else
		write(1, "SIM\n", 4);
	return (0);
}
