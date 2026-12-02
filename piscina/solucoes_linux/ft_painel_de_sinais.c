#include "ft_sinal.h"
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char **argv)
{
    for (int i = 1; i < argc; i++) {
        char c = sinal(atoi(argv[i]));
        write(1, &c, 1);
    }
    write(1, "\n", 1);
    return 0;
}
