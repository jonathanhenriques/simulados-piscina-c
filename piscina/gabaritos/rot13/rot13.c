#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;
	char		letra;

	if (argc == 2)
	{
		texto = argv[1];
		while (*texto)
		{
			letra = *texto;
			if (letra >= 'A' && letra <= 'Z')
				letra = 'A' + (letra - 'A' + 13) % 26;
			else if (letra >= 'a' && letra <= 'z')
				letra = 'a' + (letra - 'a' + 13) % 26;
			write(1, &letra, 1);
			texto++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
