#include <unistd.h>

static int separator(char c)
{
    return c == ' ' || c == '\t';
}

static const char *skip_separators(const char *p)
{
    while (separator(*p))
        p++;
    return p;
}

static const char *word_end(const char *p)
{
    while (*p && !separator(*p))
        p++;
    return p;
}

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *first = skip_separators(argv[1]);
        const char *first_end = word_end(first);
        const char *word = skip_separators(first_end);

        while (*word)
        {
            const char *end = word_end(word);

            write(1, word, end - word);
            write(1, " ", 1);
            word = skip_separators(end);
        }
        if (*first)
            write(1, first, first_end - first);
    }
    write(1, "\n", 1);
    return 0;
}
