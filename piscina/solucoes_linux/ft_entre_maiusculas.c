#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2)
        for (const char *p = argv[1]; *p; p++)
            if (*p >= 'A' && *p <= 'Z')
                write(1, p, 1);
    write(1, "\n", 1);
    return 0;
}
