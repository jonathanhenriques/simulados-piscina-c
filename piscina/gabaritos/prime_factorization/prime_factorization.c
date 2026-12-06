#include <unistd.h>

static void print_unsigned(unsigned int n)
{
    char digit = '0' + n % 10;

    if (n >= 10)
        print_unsigned(n / 10);
    write(1, &digit, 1);
}

void prime_factorization(unsigned int n)
{
    unsigned int divisor = 2;

    if (n == 1)
        print_unsigned(1);
    while (divisor <= n / divisor)
    {
        if (n % divisor)
            divisor++;
        else
        {
            print_unsigned(divisor);
            n /= divisor;
            if (n > 1)
                write(1, "*", 1);
        }
    }
    if (n > 1)
        print_unsigned(n);
    write(1, "\n", 1);
}
