#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 3 && argv[2][0] && !argv[2][1])
    {
        const char *text = argv[1];

        while (*text && *text != argv[2][0])
            text++;
        if (*text)
            write(1, text, 1);
    }
    write(1, "\n", 1);
    return 0;
}
