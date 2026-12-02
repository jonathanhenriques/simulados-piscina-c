#include <unistd.h>

void ft_mostrar_digitos_pares(void)
{
    for (char c = '0'; c <= '9'; c += 2)
        write(1, &c, 1);
}
