#include "ponto.h"

int	point_quadrant(struct s_ponto p)
{
	if ((!p.x) || (!p.y))
		return (0);
	if (p.y > 0)
	{
		if (p.x > 0)
			return (1);
		return (2);
	}
	if (p.x > 0)
		return (4);
	return (3);
}
