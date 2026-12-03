int	lowest_active_channel(int byte)
{
	int	i;

	if (byte == 0)
		return (-1);
	i = 0;
	while ((byte & 1) == 0)
	{
		byte >>= 1;
		i++;
	}
	return (i);
}
