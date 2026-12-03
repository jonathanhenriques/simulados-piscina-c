#include <unistd.h>

static int	colocar(char linhas[6], int coluna)
{
	int		total;
	char	linha;
	int		i;
	int		d;
	int		gap;

	if (coluna == 6)
	{
		write(1, linhas, 6);
		write(1, "\n", 1);
		return (1);
	}
	total = 0;
	linha = '0';
	while (linha <= '5')
	{
		i = 0;
		while (i < coluna)
		{
			d = linha - linhas[i];
			gap = coluna - i;
			if (((!d) || (d == gap)) || (d == (-gap)))
				break ;
			++i;
		}
		if (i == coluna)
		{
			linhas[coluna] = linha;
			total += colocar(linhas, coluna + 1);
		}
		++linha;
	}
	return (total);
}

int	ft_ten_queens_puzzle(void)
{
	char	linhas[6];

	return (colocar(linhas, 0));
}
