#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2)
        for (unsigned i = 0; argv[1][i]; i++)
            if (i % 2 == 0)
                write(1, argv[1] + i, 1);
    write(1, "\n", 1);
    return 0;
}
