#include <unistd.h>

static size_t	comprimento(const char *s)
{
	size_t	n;

	n = 0;
	while (s[n])
		n++;
	return (n);
}

int	main(int argc, char **argv)
{
	int	i;

	i = argc - 1;
	while (i > 0)
	{
		write(1, "#", 1);
		write(1, argv[i], comprimento(argv[i]));
		write(1, "\n", 1);
		--i;
	}
	return (0);
}
