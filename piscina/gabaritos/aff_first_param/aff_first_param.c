#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*p;

	if (argc > 1)
	{
		write(1, "[", 1);
		p = argv[1];
		while (*p)
		{
			write(1, p, 1);
			++p;
		}
		write(1, "]", 1);
	}
	write(1, "\n", 1);
	return (0);
}
