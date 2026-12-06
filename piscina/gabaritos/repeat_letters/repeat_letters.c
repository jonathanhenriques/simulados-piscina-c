#include <unistd.h>

static int repetitions(char c)
{
    if (c >= 'A' && c <= 'Z')
        return c - 'A' + 1;
    if (c >= 'a' && c <= 'z')
        return c - 'a' + 1;
    return 1;
}

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *p = argv[1];

        while (*p)
        {
            int count = repetitions(*p);

            while (count-- > 0)
                write(1, p, 1);
            p++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
