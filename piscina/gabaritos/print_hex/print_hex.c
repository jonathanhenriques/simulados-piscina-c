#include <unistd.h>

int	main(int argc, char **argv)
{
	unsigned int	n;
	const char		*p;
	const char		*digits;
	char			out[8];
	unsigned int	len;

	if (argc == 2)
	{
		n = 0;
		p = argv[1];
		while (*p)
		{
			n = (n * 10) + ((unsigned int)((*p) - '0'));
			++p;
		}
		digits = "0123456789ABCDEF";
		len = 0;
		while (1)
		{
			out[len++] = digits[n % 16];
			n /= 16;
			if (!n)
				break ;
		}
		write(1, "0x", 2);
		while (len)
			write(1, &out[--len], 1);
	}
	write(1, "\n", 1);
	return (0);
}
