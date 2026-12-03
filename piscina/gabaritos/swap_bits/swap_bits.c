unsigned char	swap_bits(unsigned char byte)
{
	return ((unsigned char)((byte << 4) | (byte >> 4)));
}
