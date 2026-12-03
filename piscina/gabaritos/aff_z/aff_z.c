#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;

	texto = "z";
	if (argc == 2)
		texto = argv[1];
	while (*texto && *texto != 'z')
		texto++;
	if (*texto == 'z')
		write(1, "z", 1);
	write(1, "\n", 1);
	return (0);
}
