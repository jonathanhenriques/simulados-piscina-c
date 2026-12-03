#include <unistd.h>

static int	encaixa(const char *texto)
{
	char	pilha[200];
	int		topo;

	topo = 0;
	while (*texto)
	{
		if (*texto == '(')
			pilha[topo++] = ')';
		else if (*texto == '[')
			pilha[topo++] = ']';
		else if (*texto == '<')
			pilha[topo++] = '>';
		else if (*texto == ')' || *texto == ']' || *texto == '>')
		{
			if (topo == 0)
				return (0);
			topo--;
			if (pilha[topo] != *texto)
				return (0);
		}
		texto++;
	}
	return (topo == 0);
}

int	main(int argc, char **argv)
{
	int	i;

	i = 1;
	while (i < argc)
	{
		if (encaixa(argv[i]))
			write(1, "ok\n", 3);
		else
			write(1, "erro\n", 5);
		i++;
	}
	return (0);
}
