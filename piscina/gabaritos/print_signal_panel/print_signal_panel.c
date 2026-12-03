#include <unistd.h>

void	print_signal_panel(unsigned int disponiveis, unsigned int ocupados)
{
	while (disponiveis > 0)
	{
		write(1, "+", 1);
		disponiveis--;
	}
	write(1, "|", 1);
	while (ocupados > 0)
	{
		write(1, ".", 1);
		ocupados--;
	}
	write(1, "\n", 1);
}
