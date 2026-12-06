#include <limits.h>
#include <unistd.h>

static int is_operator(char c)
{
    return c == '+' || c == '-' || c == '*' || c == '/' || c == '%';
}

static int read_number(const char *text, long long *out)
{
    int sign = 1;
    long long value = 0;

    if (*text == '-' || *text == '+')
    {
        if (*text == '-')
            sign = -1;
        text++;
    }
    if (!*text)
        return 0;
    while (*text >= '0' && *text <= '9')
    {
        value = value * 10 + (*text - '0');
        if (value * sign < INT_MIN || value * sign > INT_MAX)
            return 0;
        text++;
    }
    *out = value * sign;
    return *text == '\0';
}

static int calculate(char operator, long long a, long long b, long long *out)
{
    if (operator == '+')
        *out = a + b;
    else if (operator == '-')
        *out = a - b;
    else if (operator == '*')
        *out = a * b;
    else if (b == 0)
        return 0;
    else if (operator == '/')
        *out = a / b;
    else
        *out = a % b;
    return *out >= INT_MIN && *out <= INT_MAX;
}

static int evaluate(char **tokens, long long *result)
{
    long long stack[64];
    unsigned int size = 0;

    while (*tokens)
    {
        const char *token = *tokens++;

        if (is_operator(token[0]) && !token[1])
        {
            if (size < 2 || !calculate(token[0], stack[size - 2], stack[size - 1], &stack[size - 2]))
                return 0;
            size--;
        }
        else
        {
            if (!read_number(token, &stack[size]))
                return 0;
            size++;
        }
    }
    if (size != 1)
        return 0;
    *result = stack[0];
    return 1;
}

static void print_unsigned(unsigned int value)
{
    char digit = '0' + value % 10;

    if (value >= 10)
        print_unsigned(value / 10);
    write(1, &digit, 1);
}

int main(int argc, char **argv)
{
    long long result;

    if (argc > 65 || !evaluate(argv + 1, &result))
        write(1, "Error", 5);
    else
    {
        if (result < 0)
        {
            write(1, "-", 1);
            result = -result;
        }
        print_unsigned((unsigned int)result);
    }
    write(1, "\n", 1);
    return 0;
}
