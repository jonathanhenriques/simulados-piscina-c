#include <unistd.h>

void ft_duplas_de_pares(void)
{
    for (char a = '0'; a < '8'; a += 2)
        for (char b = a + 2; b <= '8'; b += 2) {
            char p[] = {'0', a, ' ', '0', b};
            write(1, p, 5);
            if (a != '6')
                write(1, ", ", 2);
        }
}
