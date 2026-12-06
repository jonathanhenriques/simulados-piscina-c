#include <stdlib.h>

char *format_decimal(int n)
{
    unsigned int magnitude = (unsigned int)n;
    size_t length = 1;

    if (n < 0)
    {
        magnitude = 0u - magnitude;
        length++;
    }
    unsigned int rest = magnitude;

    while (rest >= 10)
    {
        length++;
        rest /= 10;
    }
    char *text = malloc(length + 1);

    if (!text)
        return NULL;
    text[length] = '\0';
    size_t first_digit = n < 0;

    while (length > first_digit)
    {
        text[--length] = '0' + magnitude % 10;
        magnitude /= 10;
    }
    if (n < 0)
        text[0] = '-';
    return text;
}
