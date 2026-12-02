#include "ft_ponto.h"

void ft_mover_ponto(struct s_ponto *p, int dx, int dy)
{
    p->x += dx;
    p->y += dy;
}
