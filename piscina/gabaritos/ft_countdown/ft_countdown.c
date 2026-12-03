#include <unistd.h>

void	ft_countdown(void)
{
	char	digito;

	digito = '5';
	while (digito >= '0')
	{
		write(1, &digito, 1);
		digito--;
	}
}
