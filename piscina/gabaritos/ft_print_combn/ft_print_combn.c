#include <unistd.h>

void	ft_print_combn(int n)
{
	char	buf[10];
	int		pos[10];
	int		i;
	int		primeiro;
	int		j;

	if ((n <= 0) || (n >= 10))
		return ;
	i = 0;
	while (i < n)
	{
		pos[i] = i;
		++i;
	}
	primeiro = 1;
	while (1)
	{
		if (!primeiro)
			write(1, ", ", 2);
		primeiro = 0;
		i = 0;
		while (i < n)
		{
			buf[i] = (char)('0' + pos[i]);
			++i;
		}
		write(1, buf, (size_t)n);
		i = n - 1;
		while ((i >= 0) && (pos[i] == ((10 - n) + i)))
			--i;
		if (i < 0)
			break ;
		++pos[i];
		j = i + 1;
		while (j < n)
		{
			pos[j] = pos[j - 1] + 1;
			++j;
		}
	}
}
