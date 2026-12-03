#include "caixa.h"

static int	limitar(int posicao, int limite)
{
	if (posicao < 0)
		return (0);
	if (posicao > limite)
		return (limite);
	return (posicao);
}

void	move_box_inside(struct s_caixa *caixa, int dx, int dy, int w, int h)
{
	caixa->x = limitar(caixa->x + dx, w - caixa->largura);
	caixa->y = limitar(caixa->y + dy, h - caixa->altura);
}
