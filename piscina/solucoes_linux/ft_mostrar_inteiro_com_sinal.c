#include <unistd.h>

void ft_mostrar_inteiro_com_sinal(int valor)
{
    unsigned n = valor < 0 ? 0u - (unsigned)valor : (unsigned)valor;
    char buf[16];
    int i = 0;
    do {
        buf[i++] = '0' + n % 10;
        n /= 10;
    } while (n);
    char c = valor < 0 ? '-' : '+';
    write(1, &c, 1);
    while (i)
        write(1, &buf[--i], 1);
}
