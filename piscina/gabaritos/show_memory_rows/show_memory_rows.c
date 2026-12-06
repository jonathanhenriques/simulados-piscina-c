#include <unistd.h>

static void show_row(const unsigned char *bytes, unsigned int count)
{
    const char *hex = "0123456789abcdef";
    char row[58];
    unsigned int byte = 0;
    unsigned int out = 0;

    while (byte < count)
    {
        if (byte && byte % 2 == 0)
            row[out++] = ' ';
        row[out++] = hex[bytes[byte] / 16];
        row[out++] = hex[bytes[byte] % 16];
        byte++;
    }
    while (out < 41)
        row[out++] = ' ';
    byte = 0;
    while (byte < count)
    {
        char c = '.';

        if (bytes[byte] >= 32 && bytes[byte] <= 126)
            c = (char)bytes[byte];
        row[out++] = c;
        byte++;
    }
    row[out++] = '\n';
    write(1, row, out);
}

void show_memory_rows(const void *data, unsigned int size)
{
    const unsigned char *bytes = data;

    while (size)
    {
        unsigned int count = size;

        if (count > 16)
            count = 16;
        show_row(bytes, count);
        bytes += count;
        size -= count;
    }
}
