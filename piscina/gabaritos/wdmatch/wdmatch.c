#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*buscar;
	const char	*p;

	if (argc == 3)
	{
		buscar = argv[1];
		p = argv[2];
		while ((*buscar) && (*p))
		{
			if ((*buscar) == (*p))
				++buscar;
			++p;
		}
		if (!(*buscar))
		{
			write(1, argv[1], (size_t)(buscar - argv[1]));
			write(1, "\n", 1);
		}
	}
	return (0);
}
