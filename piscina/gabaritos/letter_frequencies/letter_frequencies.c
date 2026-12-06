#include <unistd.h>

static void write_count(unsigned int n)
{
    char digit = '0' + n % 10;

    if (n >= 10)
        write_count(n / 10);
    write(1, &digit, 1);
}

static int letter_index(char c)
{
    if (c >= 'A' && c <= 'Z')
        return c - 'A';
    if (c >= 'a' && c <= 'z')
        return c - 'a';
    return -1;
}

int main(int argc, char **argv)
{
    unsigned int count[26] = {0};
    char order[26];
    unsigned int used = 0;

    if (argc == 2)
    {
        const char *p = argv[1];

        while (*p)
        {
            int index = letter_index(*p);

            if (index >= 0 && count[index]++ == 0)
                order[used++] = 'a' + index;
            p++;
        }
        unsigned int i = 0;

        while (i < used)
        {
            if (i)
                write(1, " ", 1);
            write(1, order + i, 1);
            write(1, ":", 1);
            write_count(count[order[i] - 'a']);
            i++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
