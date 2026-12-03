#include <unistd.h>
#include "ft_stock_str.h"

static void	escrever_linha(const char *texto)
{
	size_t	tamanho;

	tamanho = 0;
	while (texto[tamanho])
		tamanho++;
	write(1, texto, tamanho);
	write(1, "\n", 1);
}

static void	escrever_inteiro(long long numero)
{
	char	digito;

	if (numero < 0)
	{
		write(1, "-", 1);
		numero = -numero;
	}
	if (numero >= 10)
		escrever_inteiro(numero / 10);
	digito = '0' + numero % 10;
	write(1, &digito, 1);
}

void	ft_show_tab(struct s_stock_str *par)
{
	while (par->str)
	{
		escrever_linha(par->str);
		escrever_inteiro(par->size);
		write(1, "\n", 1);
		escrever_linha(par->copy);
		par++;
	}
}
