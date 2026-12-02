#include <unistd.h>

int main(int argc, char **argv)
{
    const char *texto;
    char letra;

    if (argc == 2) {
        texto = argv[1];
        while (*texto) {
            letra = *texto++;
            if (letra >= 'A' && letra <= 'Z')
                letra = letra - 'A' + 'a';
            else if (letra >= 'a' && letra <= 'z')
                letra = letra - 'a' + 'A';
            write(1, &letra, 1);
        }
    }
    write(1, "\n", 1);
    return 0;
}
