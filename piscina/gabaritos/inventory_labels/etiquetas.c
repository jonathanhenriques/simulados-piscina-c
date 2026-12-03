#include "etiquetas.h"

char	classificar_etiqueta(const char *texto)
{
	if (*texto == '\0')
		return ('-');
	if (*texto == '!')
		return ('P');
	while (texto[1])
		texto++;
	if (*texto == '?')
		return ('D');
	return ('N');
}
