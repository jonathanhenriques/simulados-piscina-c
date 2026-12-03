#include <unistd.h>

void	ft_print_comb(void)
{
	char	a;
	char	b;
	char	c;
	char	buf[3];

	a = '0';
	while (a <= '7')
	{
		b = a + 1;
		while (b <= '8')
		{
			c = b + 1;
			while (c <= '9')
			{
				buf[0] = a;
				buf[1] = b;
				buf[2] = c;
				write(1, buf, 3);
				if (!(((a == '7') && (b == '8')) && (c == '9')))
					write(1, ", ", 2);
				++c;
			}
			++b;
		}
		++a;
	}
}
