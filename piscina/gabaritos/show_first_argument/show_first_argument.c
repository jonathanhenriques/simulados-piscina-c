#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc > 1)
    {
        const char *first = argv[1];

        while (*first)
            write(1, first++, 1);
    }
    write(1, "\n", 1);
    return 0;
}
