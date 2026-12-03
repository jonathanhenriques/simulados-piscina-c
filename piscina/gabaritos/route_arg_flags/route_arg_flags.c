#include <unistd.h>

static int	tem_rota(const char *texto)
{
	const char	*inicio;

	inicio = texto;
	while (*texto && *texto != '/')
		texto++;
	if (texto == inicio || !*texto || !texto[1])
		return (0);
	texto++;
	while (*texto && *texto != '/')
		texto++;
	return (*texto == '\0');
}

int	main(int argc, char **argv)
{
	int	i;

	i = 1;
	while (i < argc)
	{
		if (tem_rota(argv[i]))
			write(1, "+", 1);
		else
			write(1, "-", 1);
		i++;
	}
	write(1, "\n", 1);
	return (0);
}
