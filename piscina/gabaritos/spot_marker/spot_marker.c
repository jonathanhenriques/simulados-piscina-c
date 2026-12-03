#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;

	if (argc != 2)
	{
		write(1, "uso\n", 4);
		return (0);
	}
	texto = argv[1];
	while (*texto && *texto != ':' && *texto != '@')
		texto++;
	if (*texto == '@')
		write(1, "sinal\n", 6);
	else
		write(1, "limpo\n", 6);
	return (0);
}
