unsigned int	common_bits(unsigned char a, unsigned char b)
{
	unsigned int	iguais;
	unsigned int	total;

	iguais = a & b;
	total = 0;
	while (iguais)
	{
		total += iguais & 1;
		iguais >>= 1;
	}
	return (total);
}
