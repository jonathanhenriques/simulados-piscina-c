#include "sinal.h"

char	sinal(int n)
{
	if (n < 0)
		return ('-');
	if (n > 0)
		return ('+');
	return ('0');
}
