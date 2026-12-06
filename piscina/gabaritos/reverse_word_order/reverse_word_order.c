#include <unistd.h>

static int separator(char c)
{
    return c == ' ' || c == '\t';
}

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *begin = argv[1];
        const char *end = begin;
        int printed_word = 0;

        while (*end)
            end++;
        while (end > begin)
        {
            while (end > begin && separator(end[-1]))
                end--;
            const char *word = end;

            while (word > begin && !separator(word[-1]))
                word--;
            if (word != end)
            {
                if (printed_word)
                    write(1, " ", 1);
                write(1, word, end - word);
                printed_word = 1;
            }
            end = word;
        }
    }
    write(1, "\n", 1);
    return 0;
}
