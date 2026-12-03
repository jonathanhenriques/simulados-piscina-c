#include <unistd.h>

void	lamp_cycle(unsigned int n)
{
	const char	*letras;
	unsigned int	i;

	letras = "rva";
	i = 0;
	while (i < n)
	{
		write(1, &letras[i % 3], 1);
		i++;
	}
	write(1, "\n", 1);
}
