#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 3)
    {
        unsigned char available[128] = {0};
        const unsigned char *second = (const unsigned char *)argv[2];
        const unsigned char *first = (const unsigned char *)argv[1];

        while (*second)
            available[*second++] = 1;
        while (*first)
        {
            if (available[*first])
            {
                write(1, first, 1);
                available[*first] = 0;
            }
            first++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
