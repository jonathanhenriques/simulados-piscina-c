#include "ponto.h"

int	point_quadrant(struct s_ponto p)
{
	if (p.x == 0 || p.y == 0)
		return (0);
	if (p.x > 0 && p.y > 0)
		return (1);
	if (p.x < 0 && p.y > 0)
		return (2);
	if (p.x < 0 && p.y < 0)
		return (3);
	return (4);
}
