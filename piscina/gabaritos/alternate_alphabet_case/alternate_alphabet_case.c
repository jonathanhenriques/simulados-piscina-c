#include <unistd.h>

int main(void)
{
    int index = 0;

    while (index < 26)
    {
        char letter = 'a' + index;

        if (index % 2)
            letter = 'A' + index;
        write(1, &letter, 1);
        index++;
    }
    write(1, "\n", 1);
    return 0;
}
