#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 3)
    {
        const char *target = argv[1];
        const char *p = argv[2];

        while (*target && *p)
        {
            if (*target == *p)
                target++;
            p++;
        }
        if (!*target && target != argv[1])
            write(1, argv[1], target - argv[1]);
    }
    write(1, "\n", 1);
    return 0;
}
