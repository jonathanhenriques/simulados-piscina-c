#include <unistd.h>
#include "etiquetas.h"

int	main(int argc, char **argv)
{
	int		i;
	char	rotulo;

	i = 1;
	while (i < argc)
	{
		if (i > 1)
			write(1, ".", 1);
		rotulo = classificar_etiqueta(argv[i]);
		write(1, &rotulo, 1);
		i++;
	}
	write(1, "\n", 1);
	return (0);
}
