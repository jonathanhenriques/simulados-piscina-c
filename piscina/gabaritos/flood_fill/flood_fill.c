static void	preencher(char **mapa, int w, int h, int x, int y, char alvo)
{
	if (((((x < 0) || (x >= w)) || (y < 0)) || (y >= h)) || (mapa[y][x] != alvo))
		return ;
	mapa[y][x] = 'X';
	preencher(mapa, w, h, x - 1, y, alvo);
	preencher(mapa, w, h, x + 1, y, alvo);
	preencher(mapa, w, h, x, y - 1, alvo);
	preencher(mapa, w, h, x, y + 1, alvo);
}

void	flood_fill(char **mapa, int largura, int altura, int x, int y)
{
	if (((((x >= 0) && (x < largura)) && (y >= 0)) && (y < altura)) && (mapa[y][x] != 'X'))
		preencher(mapa, largura, altura, x, y, mapa[y][x]);
}
