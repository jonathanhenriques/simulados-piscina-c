#include <unistd.h>

void	maff_alpha(void)
{
	char	letra;
	char	saida;

	letra = 'z';
	while (letra >= 'a')
	{
		saida = letra;
		if (('z' - letra) % 2 == 0)
			saida = letra - 'a' + 'A';
		write(1, &saida, 1);
		letra--;
	}
}
