#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;
	size_t		n;

	while (argc > 1)
	{
		argc--;
		texto = argv[argc];
		n = 0;
		while (texto[n])
			n++;
		if (n > 0)
			write(1, &texto[n - 1], 1);
	}
	write(1, "\n", 1);
	return (0);
}
