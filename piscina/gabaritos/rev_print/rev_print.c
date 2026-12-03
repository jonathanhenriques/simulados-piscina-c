#include <unistd.h>

int	main(int argc, char **argv)
{
	size_t	tamanho;

	if (argc == 2)
	{
		tamanho = 0;
		while (argv[1][tamanho])
			tamanho++;
		while (tamanho > 0)
		{
			tamanho--;
			write(1, &argv[1][tamanho], 1);
		}
	}
	write(1, "\n", 1);
	return (0);
}
