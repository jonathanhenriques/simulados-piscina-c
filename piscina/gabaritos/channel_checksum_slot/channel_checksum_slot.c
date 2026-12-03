int	channel_checksum_slot(int byte)
{
	int	i;
	int	soma;

	i = 0;
	soma = 0;
	while (byte)
	{
		if (byte & 1)
			soma += i;
		byte >>= 1;
		i++;
	}
	return (soma % 4);
}
