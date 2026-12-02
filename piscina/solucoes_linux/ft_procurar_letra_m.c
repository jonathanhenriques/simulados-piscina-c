#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2) {
        const char *texto = argv[1];

        while (*texto != '\0' && *texto != 'm')
            texto++;
        if (*texto == 'm')
            write(1, "m", 1);
        else
            write(1, "-", 1);
    }
    write(1, "\n", 1);
    return 0;
}
