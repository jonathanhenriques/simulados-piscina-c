#include <unistd.h>

void	ft_putstr_non_printable(const char *texto)
{
	const char			*hex;
	const unsigned char	*p;
	char				formato[3];

	hex = "0123456789ABCDEF";
	p = (const unsigned char *)texto;
	while (*p)
	{
		if (((*p) >= 32) && ((*p) < 127))
			write(1, p, 1);
		else
		{
			formato[0] = '%';
			formato[1] = hex[(*p) >> 4];
			formato[2] = hex[(*p) & 15];
			write(1, formato, sizeof(formato));
		}
		++p;
	}
}
