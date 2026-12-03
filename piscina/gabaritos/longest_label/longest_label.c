#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*melhor;
	size_t		maximo;
	size_t		n;
	int			i;

	melhor = "";
	maximo = 0;
	i = 1;
	while (i < argc)
	{
		n = 0;
		while (argv[i][n])
			n++;
		if (n >= maximo)
		{
			maximo = n;
			melhor = argv[i];
		}
		i++;
	}
	write(1, melhor, maximo);
	write(1, "\n", 1);
	return (0);
}
