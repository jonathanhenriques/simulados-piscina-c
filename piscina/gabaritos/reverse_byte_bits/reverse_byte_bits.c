unsigned char reverse_byte_bits(unsigned char byte)
{
    unsigned int result = 0;
    unsigned int left = 8;

    while (left)
    {
        result = (result << 1) | (byte & 1u);
        byte >>= 1;
        left--;
    }
    return (unsigned char)result;
}
