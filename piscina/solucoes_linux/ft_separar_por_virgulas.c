#include <unistd.h>

int main(int argc, char **argv)
{
    const char *texto;

    if (argc == 2) {
        texto = argv[1];
        while (*texto) {
            if (*texto == ',')
                write(1, "\n", 1);
            else
                write(1, texto, 1);
            texto++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
