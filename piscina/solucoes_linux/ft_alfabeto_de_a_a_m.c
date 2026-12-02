#include <unistd.h>

void ft_alfabeto_de_a_a_m(void)
{
    char letra = 'a';

    while (letra <= 'm') {
        write(1, &letra, 1);
        letra++;
    }
}
