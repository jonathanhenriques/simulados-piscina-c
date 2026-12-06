#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *text = argv[1];

        while (*text == ' ' || *text == '\t')
            text++;
        while (*text && *text != ' ' && *text != '\t')
            write(1, text++, 1);
    }
    write(1, "\n", 1);
    return 0;
}
