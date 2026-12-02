#include <unistd.h>

int main(int argc, char **argv)
{
    for (int i = 1; i < argc; i++) {
        if (i > 1)
            write(1, "|", 1);
        for (const char *p = argv[i]; *p; p++)
            write(1, p, 1);
    }
    write(1, "\n", 1);
    return 0;
}
