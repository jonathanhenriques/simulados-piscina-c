#include <unistd.h>

void ft_mostrar_multiplos_de_tres(void)
{
    char digito = '0';

    while (digito <= '9') {
        write(1, &digito, 1);
        digito += 3;
    }
}
