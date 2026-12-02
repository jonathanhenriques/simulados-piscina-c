#include <unistd.h>

int main(int argc, char **argv)
{
    int indice;

    for (indice = 1; indice < argc; indice++) {
        const char *texto = argv[indice];

        write(1, "> ", 2);
        while (*texto)
            write(1, texto++, 1);
        write(1, "\n", 1);
    }
    return 0;
}
