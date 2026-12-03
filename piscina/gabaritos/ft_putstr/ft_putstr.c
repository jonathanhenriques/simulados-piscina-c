#include <unistd.h>

void	ft_putstr(const char *texto)
{
	write(1, "|", 1);
	while (*texto)
		write(1, texto++, 1);
	write(1, "|", 1);
}
