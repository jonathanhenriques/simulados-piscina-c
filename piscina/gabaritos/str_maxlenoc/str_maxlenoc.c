#include <unistd.h>

static size_t	comprimento(const char *s)
{
	size_t	n;

	n = 0;
	while (s[n])
		n++;
	return (n);
}

static unsigned char	minuscula(unsigned char c)
{
	if ((c >= 'A') && (c <= 'Z'))
		c += 'a' - 'A';
	return (c);
}

static int	contem(const char *s, const char *alvo, size_t n)
{
	size_t	i;

	while (*s)
	{
		i = 0;
		while (((i < n) && s[i]) && (minuscula(s[i]) == minuscula(alvo[i])))
			i++;
		if (i == n)
			return (1);
		s++;
	}
	return (0);
}

static void	mostrar(char **argv, int argc)
{
	size_t	len;
	size_t	inicio;
	size_t	melhor;
	size_t	i;
	int		arg;

	len = comprimento(argv[1]);
	inicio = 0;
	melhor = 0;
	i = 0;
	while ((i + melhor) < len)
	{
		arg = 2;
		while ((arg < argc) && contem(argv[arg], argv[1] + i, melhor + 1))
			arg++;
		if (arg == argc)
		{
			inicio = i;
			melhor++;
		}
		else
			i++;
	}
	write(1, argv[1] + inicio, melhor);
}

int	main(int argc, char **argv)
{
	if (argc > 1)
		mostrar(argv, argc);
	write(1, "\n", 1);
	return (0);
}
