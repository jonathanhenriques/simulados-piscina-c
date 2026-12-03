#include <unistd.h>

static void	mostrar(const unsigned char *a, const unsigned char *b)
{
	unsigned char	presentes[256];
	unsigned int	i;

	i = 0;
	while (i < 256)
	{
		presentes[i] = 0;
		i++;
	}
	while (*b)
	{
		presentes[*b] = 1;
		b++;
	}
	while (*a)
	{
		if (presentes[*a])
		{
			write(1, a, 1);
			presentes[*a] = 0;
		}
		a++;
	}
}

int	main(int argc, char **argv)
{
	if (argc == 3)
		mostrar((unsigned char *)argv[1], (unsigned char *)argv[2]);
	write(1, "\n", 1);
	return (0);
}
