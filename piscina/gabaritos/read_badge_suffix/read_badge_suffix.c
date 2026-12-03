#include <stddef.h>

int	read_badge_suffix(const char *texto)
{
	size_t	inicio;
	size_t	fim;
	int		numero;

	fim = 0;
	while (texto[fim])
		fim++;
	inicio = fim;
	while (inicio > 0 && texto[inicio - 1] >= '0' && texto[inicio - 1] <= '9')
		inicio--;
	if (inicio == fim)
		return (-1);
	numero = 0;
	while (inicio < fim)
	{
		numero = numero * 10 + texto[inicio] - '0';
		inicio++;
	}
	return (numero);
}
