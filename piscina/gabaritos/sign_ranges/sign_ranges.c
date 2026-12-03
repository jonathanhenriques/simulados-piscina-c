#include <unistd.h>

static char	sinal(const char *texto)
{
	char	classe;

	while (*texto == ' ' || (*texto >= '\t' && *texto <= '\r'))
		texto++;
	classe = 'P';
	if (*texto == '-')
		classe = 'N';
	if (*texto == '+' || *texto == '-')
		texto++;
	while (*texto == '0')
		texto++;
	if (*texto >= '1' && *texto <= '9')
		return (classe);
	return ('Z');
}

int	main(int argc, char **argv)
{
	int		i;
	char	marca;

	i = 1;
	while (i < argc)
	{
		marca = sinal(argv[i]);
		write(1, &marca, 1);
		i++;
	}
	write(1, "\n", 1);
	return (0);
}
