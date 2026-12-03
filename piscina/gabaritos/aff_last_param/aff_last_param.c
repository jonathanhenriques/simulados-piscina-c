#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;

	if (argc > 1)
	{
		texto = argv[argc - 1];
		while ((*texto) != '\0')
		{
			write(1, texto, 1);
			texto++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
