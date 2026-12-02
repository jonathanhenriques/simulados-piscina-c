#include "ft_par.h"
#include <stdlib.h>
#include <unistd.h>

static void escrever_decimal(unsigned valor)
{
    char digito;
    if (valor >= 10)
        escrever_decimal(valor / 10);
    digito = '0' + valor % 10;
    write(1, &digito, 1);
}

int main(int argc, char **argv)
{
    unsigned total = 0;
    for (int i = 1; i < argc; i++)
        total += eh_par(atoi(argv[i]));
    escrever_decimal(total);
    write(1, "\n", 1);
    return 0;
}
