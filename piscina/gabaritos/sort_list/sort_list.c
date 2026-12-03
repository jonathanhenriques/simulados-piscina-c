#include "nos.h"

struct no	*sort_list(struct no *inicio, int (*comparar)(int, int))
{
	struct no	*ordenada;
	struct no	*atual;
	struct no	**pos;

	ordenada = 0;
	while (inicio)
	{
		atual = inicio;
		inicio = inicio->seguinte;
		pos = &ordenada;
		while ((*pos) && (comparar((*pos)->valor, atual->valor) <= 0))
			pos = &(*pos)->seguinte;
		atual->seguinte = *pos;
		*pos = atual;
	}
	return (ordenada);
}
