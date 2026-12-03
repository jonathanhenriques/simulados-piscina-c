unsigned int	swap_equal_nibbles(unsigned char octeto)
{
	unsigned int	mascara;
	unsigned int	total;
	unsigned int	j;

	mascara = (octeto ^ (octeto >> 4)) & 15;
	total = 0;
	j = 0;
	while (j < 4)
	{
		total += ((mascara >> j) & 1) == 0;
		j++;
	}
	return (total);
}
