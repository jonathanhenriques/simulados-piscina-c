#include <unistd.h>

int main(int argc, char **argv)
{
    for (int i = 1; i < argc; i++)
        if (*argv[i])
            write(1, argv[i], 1);
    write(1, "\n", 1);
    return 0;
}
