#include <unistd.h>

void ft_fim_do_alfabeto(void)
{
    char letra = 'v';

    while (letra <= 'z') {
        write(1, &letra, 1);
        letra++;
    }
}
