#include <stdio.h>
#include <stdlib.h>

static int classe_do_sinal(int numero)
{
    return (numero > 0) - (numero < 0);
}

int main(int argc, char **argv)
{
    unsigned int total = 0;

    for (int i = 2; i < argc; i++) {
        if (classe_do_sinal(atoi(argv[i - 1])) == classe_do_sinal(atoi(argv[i])))
            total++;
    }
    printf("%u\n", total);
    return 0;
}
