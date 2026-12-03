#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*s;

	if (argc != 2)
	{
		write(1, "a\n", 2);
		return (0);
	}
	s = argv[1];
	while (*s)
	{
		if ((*s) == 'a')
		{
			write(1, "a\n", 2);
			return (0);
		}
		++s;
	}
	write(1, "\n", 1);
	return (0);
}
