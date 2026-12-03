#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	char	c;
	char	base;

	if (argc == 2)
	{
		s = argv[1];
		while (*s)
		{
			c = *s;
			if ((c >= 'A') && (c <= 'Z'))
				base = 'A';
			else
				base = 'a';
			if ((c >= base) && (c <= (base + 25)))
				c = base + (((c - base) + 13) % 26);
			write(1, &c, 1);
			++s;
		}
	}
	write(1, "\n", 1);
	return (0);
}
