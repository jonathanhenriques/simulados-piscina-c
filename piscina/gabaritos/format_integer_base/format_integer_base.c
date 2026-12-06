#include <stdlib.h>

char *format_integer_base(int n, unsigned int base)
{
    const char *digits = "0123456789abcdef";
    unsigned int magnitude = (unsigned int)n;
    size_t sign = n < 0;
    size_t length = sign + 1;

    if (base < 2 || base > 16)
        return NULL;
    if (sign)
        magnitude = 0u - magnitude;
    unsigned int rest = magnitude;

    while (rest >= base)
    {
        rest /= base;
        length++;
    }
    char *text = malloc(length + 1);

    if (!text)
        return NULL;
    text[length] = '\0';
    while (length > sign)
    {
        text[--length] = digits[magnitude % base];
        magnitude /= base;
    }
    if (sign)
        text[0] = '-';
    return text;
}
