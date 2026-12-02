#include <unistd.h>

void ft_marcar_sinal(int n)
{
    char sinal = '0';

    if (n < 0)
        sinal = '-';
    else if (n > 0)
        sinal = '+';
    write(1, &sinal, 1);
}
