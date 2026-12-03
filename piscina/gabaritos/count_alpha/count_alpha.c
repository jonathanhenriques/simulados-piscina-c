#include <unistd.h>

static void	escrever_natural(unsigned int n)
{
	char	digito;

	if (n >= 10)
		escrever_natural(n / 10);
	digito = '0' + (n % 10);
	write(1, &digito, 1);
}

static void	contar(const char *s, unsigned int *frequencia)
{
	unsigned int	i;
	unsigned char	letra;

	i = 0;
	while (i < 26)
	{
		frequencia[i] = 0;
		i++;
	}
	while (*s)
	{
		letra = *s;
		if ((letra >= 'A') && (letra <= 'Z'))
			letra += 'a' - 'A';
		if ((letra >= 'a') && (letra <= 'z'))
			frequencia[letra - 'a']++;
		s++;
	}
}

static void	mostrar(unsigned int *frequencia)
{
	unsigned int	i;
	int				anterior;
	char			letra;

	i = 0;
	anterior = 0;
	while (i < 26)
	{
		if (frequencia[i])
		{
			if (anterior)
				write(1, ",", 1);
			anterior = 1;
			letra = 'a' + i;
			write(1, &letra, 1);
			write(1, ":", 1);
			escrever_natural(frequencia[i]);
		}
		i++;
	}
}

int	main(int argc, char **argv)
{
	unsigned int	frequencia[26];

	if (argc == 2)
	{
		contar(argv[1], frequencia);
		mostrar(frequencia);
	}
	write(1, "\n", 1);
	return (0);
}
