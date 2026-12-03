#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	int		encontrou;

	if (argc == 2)
	{
		s = argv[1];
		encontrou = 0;
		while (*s)
		{
			while (((*s) == ' ') || ((*s) == '\t'))
				++s;
			if (!(*s))
				break ;
			if (encontrou)
				write(1, "..", 2);
			encontrou = 1;
			while (((*s) && ((*s) != ' ')) && ((*s) != '\t'))
				write(1, s++, 1);
		}
	}
	write(1, "\n", 1);
	return (0);
}
