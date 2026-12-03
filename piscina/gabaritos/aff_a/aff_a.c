#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;

	texto = "a";
	if (argc == 2)
		texto = argv[1];
	while (*texto && *texto != 'a')
		texto++;
	if (*texto == 'a')
		write(1, "a", 1);
	write(1, "\n", 1);
	return (0);
}
