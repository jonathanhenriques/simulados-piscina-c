#include <unistd.h>

void ft_mostrar_sinal_menos(int numero)
{
    if (numero < 0)
        write(1, "-", 1);
}
