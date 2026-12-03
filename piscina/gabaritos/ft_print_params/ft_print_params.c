#include <unistd.h>

int	main(int argc, char **argv)
{
	int			i;
	const char	*texto;

	i = 1;
	while (i < argc)
	{
		texto = argv[i];
		write(1, "> ", 2);
		while (*texto)
		{
			write(1, texto, 1);
			texto++;
		}
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
