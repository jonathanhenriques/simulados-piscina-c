#include <unistd.h>

static void	hex_byte(unsigned char byte)
{
	const char	*hex;
	char		buf[2];

	hex = "0123456789ABCDEF";
	buf[0] = hex[byte / 16];
	buf[1] = hex[byte % 16];
	write(1, buf, 2);
}

static void	linha(const unsigned char *bytes, unsigned int n)
{
	unsigned int	i;
	unsigned char	letra;

	i = 0;
	while (i < n)
	{
		if (i)
			write(1, " ", 1);
		hex_byte(bytes[i]);
		i++;
	}
	write(1, " |", 2);
	i = 0;
	while (i < n)
	{
		letra = bytes[i];
		if ((letra < 32) || (letra > 126))
			letra = '?';
		write(1, &letra, 1);
		i++;
	}
	write(1, "\n", 1);
}

void	print_memory(const unsigned char *bytes, unsigned int n)
{
	while (n >= 8)
	{
		linha(bytes, 8);
		bytes += 8;
		n -= 8;
	}
	if (n)
		linha(bytes, n);
}
