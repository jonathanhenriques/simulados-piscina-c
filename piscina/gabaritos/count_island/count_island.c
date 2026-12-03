#include <unistd.h>

static void	marcar(char mapa[16][16], int w, int h, int x, int y, char label)
{
	int	dy;
	int	dx;

	if (((((x < 0) || (x >= w)) || (y < 0)) || (y >= h)) || (mapa[y][x] != '+'))
		return ;
	mapa[y][x] = label;
	dy = -1;
	while (dy <= 1)
	{
		dx = -1;
		while (dx <= 1)
		{
			marcar(mapa, w, h, x + dx, y + dy, label);
			++dx;
		}
		++dy;
	}
}

int	main(void)
{
	char	mapa[16][16];
	char	c;
	int		height;
	int		width;
	int		col;
	char	label;
	int		y;
	int		x;

	height = 0;
	width = 0;
	col = 0;
	while (read(0, &c, 1) == 1)
	{
		if (c == '\n')
		{
			width = col;
			col = 0;
			++height;
		}
		else
			mapa[height][col++] = c;
	}
	label = 'A';
	y = 0;
	while (y < height)
	{
		x = 0;
		while (x < width)
		{
			if (mapa[y][x] == '+')
				marcar(mapa, width, height, x, y, label++);
			++x;
		}
		++y;
	}
	y = 0;
	while (y < height)
	{
		write(1, mapa[y], (size_t)width);
		write(1, "\n", 1);
		++y;
	}
	return (0);
}
