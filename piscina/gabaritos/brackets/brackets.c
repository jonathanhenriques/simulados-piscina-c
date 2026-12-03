#include <unistd.h>

int	main(int argc, char **argv)
{
	int		i;
	char	pilha[200];
	int		topo;
	int		correto;
	char	*s;
	char	abrir;

	i = 1;
	while (i < argc)
	{
		topo = 0;
		correto = 1;
		s = argv[i];
		while ((*s) && correto)
		{
			if ((((*s) == '(') || ((*s) == '[')) || ((*s) == '<'))
				pilha[topo++] = *s;
			else if ((((*s) == ')') || ((*s) == ']')) || ((*s) == '>'))
			{
				if ((*s) == ')')
					abrir = '(';
				else if ((*s) == ']')
					abrir = '[';
				else
					abrir = '<';
				if ((!topo) || (pilha[--topo] != abrir))
					correto = 0;
			}
			++s;
		}
		if (correto && (!topo))
			write(1, "ok\n", 3);
		else
			write(1, "erro\n", 5);
		++i;
	}
	return (0);
}
