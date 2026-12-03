#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;

	while (argc > 1)
	{
		argc--;
		texto = argv[argc];
		write(1, "#", 1);
		while (*texto)
			write(1, texto++, 1);
		write(1, "\n", 1);
	}
	return (0);
}
