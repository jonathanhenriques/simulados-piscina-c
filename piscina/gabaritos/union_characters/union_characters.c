#include <unistd.h>

int main(int argc, char **argv)
{
    unsigned char seen[128] = {0};

    if (argc == 3)
    {
        int i = 1;

        while (i < argc)
        {
            const unsigned char *p = (const unsigned char *)argv[i];

            while (*p)
            {
                if (!seen[*p])
                {
                    write(1, p, 1);
                    seen[*p] = 1;
                }
                p++;
            }
            i++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
