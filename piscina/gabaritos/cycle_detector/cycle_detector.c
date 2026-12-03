#include "nos.h"

unsigned int	cycle_detector(const struct no *inicio)
{
	const struct no	*lento;
	const struct no	*rapido;
	unsigned int	n;

	lento = inicio;
	rapido = inicio;
	while (rapido && rapido->seguinte)
	{
		lento = lento->seguinte;
		rapido = rapido->seguinte->seguinte;
		if (lento == rapido)
		{
			n = 1;
			rapido = rapido->seguinte;
			while (rapido != lento)
			{
				++n;
				rapido = rapido->seguinte;
			}
			return (n);
		}
	}
	return (0);
}
