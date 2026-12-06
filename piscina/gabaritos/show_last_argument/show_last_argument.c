#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc > 1)
    {
        const char *last = argv[argc - 1];

        while (*last)
            write(1, last++, 1);
    }
    write(1, "\n", 1);
    return 0;
}
