#include <unistd.h>

void ft_pares_de_digitos(void)
{
    for (char a = '0'; a < '9'; a++)
        for (char b = a + 1; b <= '9'; b++) {
            char p[] = {a, b};
            write(1, p, 2);
            if (a != '8' || b != '9')
                write(1, ", ", 2);
        }
}
