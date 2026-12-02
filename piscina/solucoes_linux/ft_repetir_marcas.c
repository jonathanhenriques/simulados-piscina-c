#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc != 2) {
        write(1, "\n", 1);
        return 0;
    }
    for (const char *p = argv[1]; *p; p++) {
        for (int i = 0; i < *p - '0'; i++)
            write(1, "*", 1);
        write(1, "\n", 1);
    }
    return 0;
}
