#include <stdint.h>

/* Constants and rounds specified in RFC 1321, section 3. */
static const uint32_t constants[64] = {
    0xd76aa478u, 0xe8c7b756u, 0x242070dbu, 0xc1bdceeeu, 0xf57c0fafu, 0x4787c62au,
    0xa8304613u, 0xfd469501u, 0x698098d8u, 0x8b44f7afu, 0xffff5bb1u, 0x895cd7beu,
    0x6b901122u, 0xfd987193u, 0xa679438eu, 0x49b40821u, 0xf61e2562u, 0xc040b340u,
    0x265e5a51u, 0xe9b6c7aau, 0xd62f105du, 0x02441453u, 0xd8a1e681u, 0xe7d3fbc8u,
    0x21e1cde6u, 0xc33707d6u, 0xf4d50d87u, 0x455a14edu, 0xa9e3e905u, 0xfcefa3f8u,
    0x676f02d9u, 0x8d2a4c8au, 0xfffa3942u, 0x8771f681u, 0x6d9d6122u, 0xfde5380cu,
    0xa4beea44u, 0x4bdecfa9u, 0xf6bb4b60u, 0xbebfbc70u, 0x289b7ec6u, 0xeaa127fau,
    0xd4ef3085u, 0x04881d05u, 0xd9d4d039u, 0xe6db99e5u, 0x1fa27cf8u, 0xc4ac5665u,
    0xf4292244u, 0x432aff97u, 0xab9423a7u, 0xfc93a039u, 0x655b59c3u, 0x8f0ccc92u,
    0xffeff47du, 0x85845dd1u, 0x6fa87e4fu, 0xfe2ce6e0u, 0xa3014314u, 0x4e0811a1u,
    0xf7537e82u, 0xbd3af235u, 0x2ad7d2bbu, 0xeb86d391u,
};

static const unsigned int shifts[4][4] = {
    {7, 12, 17, 22}, {5, 9, 14, 20}, {4, 11, 16, 23}, {6, 10, 15, 21}
};

static uint32_t rotate_left(uint32_t value, unsigned int bits)
{
    return (value << bits) | (value >> (32 - bits));
}

static void compress(uint32_t state[4], const unsigned char block[64])
{
    uint32_t a = state[0];
    uint32_t b = state[1];
    uint32_t c = state[2];
    uint32_t d = state[3];
    uint32_t words[16];

    unsigned int i = 0;

    while (i < 16)
    {
        const unsigned char *p = block + 4 * i;

        words[i] = p[0] | (uint32_t)p[1] << 8 | (uint32_t)p[2] << 16 | (uint32_t)p[3] << 24;
        i++;
    }
    i = 0;
    while (i < 64)
    {
        uint32_t mixed;
        unsigned int word;

        if (i < 16)
        {
            mixed = (b & c) | (~b & d);
            word = i;
        }
        else if (i < 32)
        {
            mixed = (b & d) | (c & ~d);
            word = (5 * i + 1) % 16;
        }
        else if (i < 48)
        {
            mixed = b ^ c ^ d;
            word = (3 * i + 5) % 16;
        }
        else
        {
            mixed = c ^ (b | ~d);
            word = (7 * i) % 16;
        }
        uint32_t next_b = b + rotate_left(a + mixed + constants[i] + words[word], shifts[i / 16][i % 4]);

        a = d;
        d = c;
        c = b;
        b = next_b;
        i++;
    }
    state[0] += a;
    state[1] += b;
    state[2] += c;
    state[3] += d;
}

void md5_text(const char *text, char out[33])
{
    uint32_t state[4] = {0x67452301u, 0xefcdab89u, 0x98badcfeu, 0x10325476u};
    unsigned int length = 0;
    const char *hex = "0123456789abcdef";

    while (text[length])
        length++;
    unsigned int total = ((length + 8) / 64 + 1) * 64;
    uint64_t bits = (uint64_t)length * 8;

    unsigned int offset = 0;

    while (offset < total)
    {
        unsigned char block[64];

        unsigned int i = 0;

        while (i < 64)
        {
            unsigned int index = offset + i;

            if (index < length)
                block[i] = (unsigned char)text[index];
            else if (index == length)
                block[i] = 0x80;
            else if (index >= total - 8)
                block[i] = (unsigned char)(bits >> (8 * (index - (total - 8))));
            else
                block[i] = 0;
            i++;
        }
        compress(state, block);
        offset += 64;
    }
    unsigned int i = 0;

    while (i < 16)
    {
        unsigned int byte = (state[i / 4] >> (8 * (i % 4))) & 255u;

        out[2 * i] = hex[byte >> 4];
        out[2 * i + 1] = hex[byte & 15u];
        i++;
    }
    out[32] = '\0';
}
