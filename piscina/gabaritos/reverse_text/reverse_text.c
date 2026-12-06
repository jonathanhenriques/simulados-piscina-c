#include <stddef.h>

char *reverse_text(char *text)
{
    size_t length = 0;

    while (text[length])
        length++;
    size_t i = 0;

    while (i < length / 2)
    {
        char saved = text[i];

        text[i] = text[length - 1 - i];
        text[length - 1 - i] = saved;
        i++;
    }
    return text;
}
