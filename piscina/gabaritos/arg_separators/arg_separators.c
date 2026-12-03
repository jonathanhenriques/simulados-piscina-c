#include <unistd.h>

int	main(int argc, char **argv)
{
	int			i;
	const char	*p;

	i = 1;
	while (i < argc)
	{
		if (i > 1)
			write(1, "|", 1);
		p = argv[i];
		while (*p)
		{
			write(1, p, 1);
			p++;
		}
		i++;
	}
	write(1, "\n", 1);
	return (0);
}
