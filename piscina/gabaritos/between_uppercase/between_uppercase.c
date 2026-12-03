#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*p;

	if (argc == 2)
	{
		p = argv[1];
		while (*p)
		{
			if (((*p) >= 'A') && ((*p) <= 'Z'))
				write(1, p, 1);
			p++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
