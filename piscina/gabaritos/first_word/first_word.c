#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;
	size_t		tamanho;

	if (argc == 2)
	{
		texto = argv[1];
		while (*texto == ' ' || *texto == '\t')
			texto++;
		tamanho = 0;
		while (texto[tamanho] && texto[tamanho] != ' '
			&& texto[tamanho] != '\t')
			tamanho++;
		write(1, texto, tamanho);
	}
	write(1, "\n", 1);
	return (0);
}
