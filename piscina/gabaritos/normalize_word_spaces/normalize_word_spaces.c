#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *p = argv[1];
        int printed_word = 0;

        while (*p)
        {
            while (*p == ' ' || *p == '\t')
                p++;
            const char *word = p;

            while (*p && *p != ' ' && *p != '\t')
                p++;
            if (p != word)
            {
                if (printed_word)
                    write(1, " ", 1);
                write(1, word, p - word);
                printed_word = 1;
            }
        }
    }
    write(1, "\n", 1);
    return 0;
}
