#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2)
    {
        const char *p = argv[1];

        while (*p)
        {
            char c = *p;

            if (c >= 'A' && c <= 'Z')
            {
                if (p != argv[1])
                    write(1, "_", 1);
                c += 'a' - 'A';
            }
            write(1, &c, 1);
            p++;
        }
    }
    write(1, "\n", 1);
    return 0;
}
