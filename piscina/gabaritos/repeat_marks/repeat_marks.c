#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*p;
	int			i;

	if (argc != 2)
	{
		write(1, "\n", 1);
		return (0);
	}
	p = argv[1];
	while (*p)
	{
		i = 0;
		while (i < ((*p) - '0'))
		{
			write(1, "*", 1);
			i++;
		}
		write(1, "\n", 1);
		p++;
	}
	return (0);
}
