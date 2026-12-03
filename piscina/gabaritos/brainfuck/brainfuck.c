#include <unistd.h>

int	main(int argc, char **argv)
{
	unsigned char	fita[128];
	int				indice;
	unsigned int	pos;
	const char		*p;
	int				depth;

	if (argc != 2)
	{
		write(1, "\n", 1);
		return (0);
	}
	indice = 0;
	while (indice < 128)
	{
		fita[indice] = 0;
		indice++;
	}
	pos = 0;
	p = argv[1];
	while (*p)
	{
		if ((*p) == '<')
			pos = (pos + 127) % 128;
		else if ((*p) == '>')
			pos = (pos + 1) % 128;
		else if ((*p) == '+')
			++fita[pos];
		else if ((*p) == '-')
			--fita[pos];
		else if ((*p) == '!')
			fita[pos] = 0;
		else if ((*p) == '.')
			write(1, &fita[pos], 1);
		else if (((*p) == '[') && (!fita[pos]))
		{
			depth = 1;
			while (depth)
			{
				++p;
				depth += ((*p) == '[') - ((*p) == ']');
			}
		}
		else if (((*p) == ']') && fita[pos])
		{
			depth = 1;
			while (depth)
			{
				--p;
				depth += ((*p) == ']') - ((*p) == '[');
			}
		}
		++p;
	}
	return (0);
}
