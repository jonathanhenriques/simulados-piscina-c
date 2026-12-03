#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*digito;
	int			quantidade;

	if (argc != 2)
	{
		write(1, "\n", 1);
		return (0);
	}
	digito = argv[1];
	while (*digito)
	{
		quantidade = *digito - '0';
		while (quantidade > 0)
		{
			write(1, "*", 1);
			quantidade--;
		}
		write(1, "\n", 1);
		digito++;
	}
	return (0);
}
