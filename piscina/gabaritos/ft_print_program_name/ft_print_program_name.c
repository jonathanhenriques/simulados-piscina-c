#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*nome;
	const char	*p;

	(void)argc;
	nome = argv[0];
	p = nome;
	while (*p)
	{
		if (*p == '/')
			nome = p + 1;
		p++;
	}
	write(1, "Programa ", 9);
	write(1, nome, p - nome);
	write(1, "\n", 1);
	return (0);
}
