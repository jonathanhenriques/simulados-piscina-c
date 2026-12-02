#include <unistd.h>

void ft_alfabeto_reverso_maiusculo(void)
{
    for (char c = 'Z'; c >= 'A'; c--)
        write(1, &c, 1);
}
