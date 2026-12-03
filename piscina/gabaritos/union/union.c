#include <unistd.h>

static void	mostrar(const unsigned char *s, unsigned char *visto)
{
	while (*s)
	{
		if (!visto[*s])
		{
			write(1, s, 1);
			visto[*s] = 1;
		}
		s++;
	}
}

int	main(int argc, char **argv)
{
	unsigned char	visto[256];
	unsigned int	i;

	if (argc == 3)
	{
		i = 0;
		while (i < 256)
		{
			visto[i] = 0;
			i++;
		}
		mostrar((unsigned char *)argv[1], visto);
		mostrar((unsigned char *)argv[2], visto);
	}
	write(1, "\n", 1);
	return (0);
}
