#include <unistd.h>

void show_byte_bits(unsigned int n)
{
    char bits[8];

    unsigned int i = 0;

    while (i < 8)
    {
        bits[i] = '0' + ((n >> (7 - i)) & 1u);
        i++;
    }
    write(1, bits, sizeof(bits));
}
