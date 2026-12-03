#include <unistd.h>

static void	escrever_decimal(unsigned int valor)
{
	char	digito;

	if (valor >= 10)
		escrever_decimal(valor / 10);
	digito = '0' + (valor % 10);
	write(1, &digito, 1);
}

int	main(void)
{
	char			buf[256];
	ssize_t			tamanho;
	unsigned int	total;
	ssize_t			i;

	total = 0;
	tamanho = read(0, buf, sizeof(buf));
	while (tamanho > 0)
	{
		i = 0;
		while (i < tamanho)
		{
			total += buf[i] == '\n';
			i++;
		}
		tamanho = read(0, buf, sizeof(buf));
	}
	escrever_decimal(total);
	write(1, "\n", 1);
	return (0);
}
