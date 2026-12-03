#include <unistd.h>

int	main(int argc, char **argv)
{
	int		i;
	int		tem_bloco;
	size_t	n;

	i = 1;
	tem_bloco = 0;
	while (i < argc)
	{
		n = 0;
		while (argv[i][n])
			n++;
		if (n > 0)
		{
			if (tem_bloco)
				write(1, "|", 1);
			write(1, "{", 1);
			write(1, argv[i], n);
			write(1, "}", 1);
			tem_bloco = 1;
		}
		i++;
	}
	write(1, "\n", 1);
	return (0);
}
