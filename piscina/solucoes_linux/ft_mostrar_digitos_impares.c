#include <unistd.h>

void ft_mostrar_digitos_impares(void)
{
    char digito = '1';

    while (digito <= '9') {
        write(1, &digito, 1);
        digito += 2;
    }
}
