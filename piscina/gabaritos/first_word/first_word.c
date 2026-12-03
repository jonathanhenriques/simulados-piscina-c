#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*word;
	const char	*end;

	if (argc == 2)
	{
		word = argv[1];
		while (((*word) == ' ') || ((*word) == '\t'))
			++word;
		end = word;
		while (((*end) && ((*end) != ' ')) && ((*end) != '\t'))
			++end;
		write(1, word, (size_t)(end - word));
	}
	write(1, "\n", 1);
	return (0);
}
