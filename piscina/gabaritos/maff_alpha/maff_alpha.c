#include <unistd.h>

void	maff_alpha(void)
{
	char	letra;
	int		maiuscula;
	char	saida;

	letra = 'z';
	maiuscula = 1;
	while (letra >= 'a')
	{
		saida = letra;
		if (maiuscula)
			saida = (letra - 'a') + 'A';
		write(1, &saida, 1);
		maiuscula = !maiuscula;
		letra--;
	}
}
