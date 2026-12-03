#include "ponto.h"

void	move_point(struct s_ponto *p, int dx, int dy)
{
	p->x += dx;
	p->y += dy;
}
