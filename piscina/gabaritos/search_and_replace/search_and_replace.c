#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*p;
	char		byte;

	if (((((argc == 4) && argv[2][0]) && (!argv[2][1])) && argv[3][0]) && (!argv[3][1]))
	{
		p = argv[1];
		while (*p)
		{
			if ((*p) == argv[2][0])
				byte = argv[3][0];
			else
				byte = *p;
			write(1, &byte, 1);
			++p;
		}
	}
	write(1, "\n", 1);
	return (0);
}
