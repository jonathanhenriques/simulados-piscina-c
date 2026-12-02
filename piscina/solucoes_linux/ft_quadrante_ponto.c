#include "ft_ponto.h"

int ft_quadrante_ponto(struct s_ponto p)
{
    if (!p.x || !p.y)
        return 0;
    if (p.y > 0)
        return p.x > 0 ? 1 : 2;
    return p.x > 0 ? 4 : 3;
}
