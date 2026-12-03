#include <unistd.h>

int	main(void)
{
	char	buf[256];
	ssize_t	tamanho;
	ssize_t	i;

	tamanho = read(0, buf, sizeof(buf));
	while (tamanho > 0)
	{
		i = 0;
		while (i < tamanho)
		{
			if (buf[i] == '\t')
				write(1, "  ", 2);
			else
				write(1, buf + i, 1);
			i++;
		}
		tamanho = read(0, buf, sizeof(buf));
	}
	return (0);
}
