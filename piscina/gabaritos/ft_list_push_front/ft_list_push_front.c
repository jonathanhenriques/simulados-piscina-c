#include <stdlib.h>
#include "nos.h"

void	ft_list_push_front(struct no **inicio, int valor)
{
	struct no	*novo;

	if (valor % 2)
		return ;
	novo = malloc(sizeof(*novo));
	if (!novo)
		return ;
	novo->valor = valor;
	novo->seguinte = *inicio;
	*inicio = novo;
}
