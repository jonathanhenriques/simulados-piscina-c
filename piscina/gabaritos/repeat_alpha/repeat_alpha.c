#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	int		numero;
	int		n;

	if (argc == 2)
	{
		s = argv[1];
		while (*s)
		{
			numero = 1;
			if (((*s) >= 'a') && ((*s) <= 'z'))
				numero = (((*s) - 'a') / 2) + 1;
			else if (((*s) >= 'A') && ((*s) <= 'Z'))
				numero = (((*s) - 'A') / 2) + 1;
			n = 0;
			while (n < numero)
			{
				write(1, s, 1);
				++n;
			}
			++s;
		}
	}
	write(1, "\n", 1);
	return (0);
}
