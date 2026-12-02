#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 3) {
        const char *a = argv[1], *b = argv[2];
        while (*a || *b) {
            if (*a)
                write(1, a++, 1);
            if (*b)
                write(1, b++, 1);
        }
    }
    write(1, "\n", 1);
    return 0;
}
