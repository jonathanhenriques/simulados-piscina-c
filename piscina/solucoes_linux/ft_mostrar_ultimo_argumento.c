#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc > 1) {
        const char *texto = argv[argc - 1];

        while (*texto != '\0') {
            write(1, texto, 1);
            texto++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
