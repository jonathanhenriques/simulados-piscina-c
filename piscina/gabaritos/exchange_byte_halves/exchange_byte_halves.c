unsigned char exchange_byte_halves(unsigned char byte)
{
    return (unsigned char)((byte << 4) | (byte >> 4));
}
