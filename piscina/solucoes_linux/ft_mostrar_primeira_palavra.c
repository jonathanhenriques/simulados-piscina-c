#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2) {
        const char *texto = argv[1];

        while (*texto == ' ')
            texto++;
        while (*texto != '\0' && *texto != ' ') {
            write(1, texto, 1);
            texto++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
