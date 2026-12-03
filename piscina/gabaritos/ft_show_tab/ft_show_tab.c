#include <unistd.h>
#include "ft_stock_str.h"

void	ft_show_tab(struct s_stock_str *par)
{
	int				i;
	int				len;
	int				n;
	char			buf[16];
	int				pos;
	unsigned int	u;

	i = 0;
	while (par[i].str)
	{
		len = 0;
		while (par[i].str[len])
			++len;
		write(1, par[i].str, (size_t)len);
		write(1, "\n", 1);
		n = par[i].size;
		pos = 0;
		if (n == 0)
			buf[pos++] = '0';
		else
		{
			if (n < 0)
				u = 0u - ((unsigned int)n);
			else
				u = (unsigned int)n;
			if (n < 0)
				write(1, "-", 1);
			while (u)
			{
				buf[pos++] = (char)('0' + (u % 10));
				u /= 10;
			}
		}
		while (pos--)
			write(1, &buf[pos], 1);
		write(1, "\n", 1);
		len = 0;
		while (par[i].copy[len])
			++len;
		write(1, par[i].copy, (size_t)len);
		write(1, "\n", 1);
		++i;
	}
}
