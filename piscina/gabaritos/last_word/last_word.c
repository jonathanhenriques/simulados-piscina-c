#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	char	*end;
	char	*begin;

	if (argc == 2)
	{
		s = argv[1];
		end = s;
		while (*end)
			++end;
		while ((end > s) && ((end[-1] == ' ') || (end[-1] == '\t')))
			--end;
		begin = end;
		while (((begin > s) && (begin[-1] != ' ')) && (begin[-1] != '\t'))
			--begin;
		if (end > begin)
			write(1, begin, (size_t)(end - begin));
	}
	write(1, "\n", 1);
	return (0);
}
