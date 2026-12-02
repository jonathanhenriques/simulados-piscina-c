#include <unistd.h>

void ft_alfabeto_de_dois_em_dois(void)
{
    for (char c = 'a'; c <= 'z'; c += 2)
        write(1, &c, 1);
}
