#include <unistd.h>

struct number
{
    const char *digits;
    int length;
    int negative;
};

static struct number parse(const char *text)
{
    struct number result = {text, 0, *text == '-'};

    if (*result.digits == '-' || *result.digits == '+')
        result.digits++;
    while (result.digits[0] == '0' && result.digits[1])
        result.digits++;
    while (result.digits[result.length])
        result.length++;
    return result;
}

static int compare_magnitudes(struct number a, struct number b)
{
    if (a.length != b.length)
        return a.length - b.length;
    int i = 0;

    while (i < a.length)
    {
        if (a.digits[i] != b.digits[i])
            return a.digits[i] - b.digits[i];
        i++;
    }
    return 0;
}

static char *add_magnitudes(struct number a, struct number b, char *end)
{
    unsigned int carry = 0;

    while (a.length || b.length || carry)
    {
        unsigned int sum = carry;

        if (a.length)
            sum += a.digits[--a.length] - '0';
        if (b.length)
            sum += b.digits[--b.length] - '0';
        *--end = '0' + sum % 10;
        carry = sum / 10;
    }
    return end;
}

static char *subtract_magnitudes(struct number larger, struct number smaller, char *end)
{
    char *start = end;
    int borrow = 0;

    while (larger.length)
    {
        int digit = larger.digits[--larger.length] - '0' - borrow;

        if (smaller.length)
            digit -= smaller.digits[--smaller.length] - '0';
        borrow = digit < 0;
        *--start = '0' + digit + 10 * borrow;
    }
    while (end - start > 1 && *start == '0')
        start++;
    return start;
}

int main(int argc, char **argv)
{
    if (argc != 3)
    {
        write(1, "\n", 1);
        return 0;
    }
    struct number a = parse(argv[1]);
    struct number b = parse(argv[2]);
    char output[257];
    char *end = output + sizeof(output);
    char *start;

    if (compare_magnitudes(a, b) < 0)
    {
        struct number saved = a;

        a = b;
        b = saved;
    }
    if (a.negative == b.negative)
        start = add_magnitudes(a, b, end);
    else
        start = subtract_magnitudes(a, b, end);
    if (a.negative && *start != '0')
        write(1, "-", 1);
    write(1, start, end - start);
    write(1, "\n", 1);
    return 0;
}
