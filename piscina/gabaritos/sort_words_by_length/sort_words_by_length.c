#include <unistd.h>

struct word
{
    const char *text;
    unsigned int length;
};

static int separator(char c)
{
    return c == ' ' || c == '\t';
}

static unsigned int split_words(const char *p, struct word *words)
{
    unsigned int count = 0;

    while (*p)
    {
        while (separator(*p))
            p++;
        const char *start = p;

        while (*p && !separator(*p))
            p++;
        if (p != start)
            words[count++] = (struct word){start, p - start};
    }
    return count;
}

static int comes_before(struct word a, struct word b)
{
    if (a.length != b.length)
        return a.length < b.length;
    unsigned int i = 0;

    while (i < a.length)
    {
        if (a.text[i] != b.text[i])
            return a.text[i] < b.text[i];
        i++;
    }
    return 0;
}

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        struct word words[256];
        unsigned int count = split_words(argv[1], words);

        unsigned int i = 1;

        while (i < count)
        {
            struct word current = words[i];
            unsigned int index = i;

            while (index > 0 && comes_before(current, words[index - 1]))
            {
                words[index] = words[index - 1];
                index--;
            }
            words[index] = current;
            i++;
        }
        i = 0;
        while (i < count)
        {
            if (i)
                write(1, " ", 1);
            write(1, words[i].text, words[i].length);
            i++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
