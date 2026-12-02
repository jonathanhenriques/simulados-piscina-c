#include <unistd.h>

void ft_contagem_de_cinco(void)
{
    char digito = '5';

    while (digito >= '0') {
        write(1, &digito, 1);
        digito--;
    }
}
