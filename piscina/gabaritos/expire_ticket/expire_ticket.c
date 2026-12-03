#include "ficha.h"

void	expire_ticket(struct s_ficha *ficha)
{
	if (ficha->ativa && ficha->saldo <= 0)
	{
		ficha->ativa = 0;
		ficha->saldo = 0;
	}
}
