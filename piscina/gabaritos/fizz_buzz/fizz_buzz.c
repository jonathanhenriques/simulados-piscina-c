#include <unistd.h>

static void write_number(unsigned int n)
{
    char digit = '0' + n % 10;

    if (n >= 10)
        write_number(n / 10);
    write(1, &digit, 1);
}

void fizz_buzz(unsigned int n)
{
    unsigned int i = 1;

    while (i <= n)
    {
        if (i % 3 == 0)
            write(1, "Fizz", 4);
        if (i % 5 == 0)
            write(1, "Buzz", 4);
        if (i % 3 != 0 && i % 5 != 0)
            write_number(i);
        write(1, "\n", 1);
        i++;
    }
}
