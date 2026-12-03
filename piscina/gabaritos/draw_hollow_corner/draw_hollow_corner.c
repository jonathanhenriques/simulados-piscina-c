#include <unistd.h>

void	draw_hollow_corner(unsigned int n)
{
	unsigned int	linha;
	unsigned int	coluna;

	linha = 0;
	while (linha < n)
	{
		coluna = 0;
		while (coluna <= linha)
		{
			if (coluna == 0 || linha + 1 == n)
				write(1, "+", 1);
			else
				write(1, ".", 1);
			coluna++;
		}
		write(1, "\n", 1);
		linha++;
	}
}
