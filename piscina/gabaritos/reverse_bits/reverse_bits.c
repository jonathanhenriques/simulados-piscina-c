unsigned char	reverse_bits(unsigned char valor)
{
	unsigned char	reverso;
	unsigned int	i;

	reverso = 0;
	i = 0;
	while (i < 8)
	{
		reverso = (unsigned char)((reverso << 1) | (valor & 1));
		valor >>= 1;
		++i;
	}
	return (reverso);
}
