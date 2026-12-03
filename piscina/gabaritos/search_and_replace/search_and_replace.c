#include <unistd.h>

int	main(int argc, char **argv)
{
	const char	*texto;
	char		byte;

	if (argc == 4 && argv[2][0] && !argv[2][1]
		&& argv[3][0] && !argv[3][1])
	{
		texto = argv[1];
		while (*texto)
		{
			byte = *texto;
			if (byte == argv[2][0])
				byte = argv[3][0];
			write(1, &byte, 1);
			texto++;
		}
	}
	write(1, "\n", 1);
	return (0);
}
