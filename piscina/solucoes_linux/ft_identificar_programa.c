#include <unistd.h>

int main(int argc, char **argv)
{
    const char *p = argv[0];
    (void)argc;
    for (char *q = argv[0]; *q; q++)
        if (*q == '/')
            p = q + 1;
    write(1, "Programa ", 9);
    while (*p)
        write(1, p++, 1);
    write(1, "\n", 1);
    return 0;
}
