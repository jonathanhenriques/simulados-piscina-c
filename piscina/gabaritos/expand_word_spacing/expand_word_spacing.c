#include <unistd.h>

static int separator(char c)
{
    return c == ' ' || c == '\t';
}

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *next = argv[1];
        int printed = 0;

        while (*next)
        {
            while (separator(*next))
                next++;
            const char *word = next;

            while (*next && !separator(*next))
                next++;
            if (word != next)
            {
                if (printed)
                    write(1, "   ", 3);
                write(1, word, next - word);
                printed = 1;
            }
        }
    }
    write(1, "\n", 1);
    return 0;
}
