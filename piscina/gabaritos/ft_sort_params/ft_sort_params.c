#include <unistd.h>

static size_t	comprimento(const char *s)
{
	size_t	n;

	n = 0;
	while (s[n])
		n++;
	return (n);
}

static int	comparar(const char *a, const char *b)
{
	while ((*a) && ((*a) == (*b)))
	{
		a++;
		b++;
	}
	return (((unsigned char)(*a)) - ((unsigned char)(*b)));
}

static void	ordenar(int argc, char **argv)
{
	int		i;
	int		j;
	char	*item;

	i = 2;
	while (i < argc)
	{
		item = argv[i];
		j = i;
		while ((j > 1) && (comparar(argv[j - 1], item) < 0))
		{
			argv[j] = argv[j - 1];
			j--;
		}
		argv[j] = item;
		i++;
	}
}

int	main(int argc, char **argv)
{
	int	i;

	ordenar(argc, argv);
	i = 1;
	while (i < argc)
	{
		write(1, "#", 1);
		write(1, argv[i], comprimento(argv[i]));
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
