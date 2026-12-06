#include <unistd.h>

static int separator(char c)
{
    return c == ' ' || c == '\t';
}

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *text = argv[1];
        const char *end = text;

        while (*end)
            end++;
        while (end > text && separator(end[-1]))
            end--;
        const char *start = end;

        while (start > text && !separator(start[-1]))
            start--;
        if (end > start)
            write(1, start, end - start);
    }
    write(1, "\n", 1);
    return 0;
}
