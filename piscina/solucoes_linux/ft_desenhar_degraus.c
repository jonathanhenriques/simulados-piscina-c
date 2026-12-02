#include <unistd.h>

void ft_desenhar_degraus(unsigned int n)
{
    for (unsigned linha = 0; linha < n; linha++) {
        for (unsigned i = 0; i <= linha; i++)
            write(1, "*", 1);
        write(1, "\n", 1);
    }
}
