int	swap_outer_pairs(int byte)
{
	int	centro;
	int	alto;
	int	baixo;

	centro = byte & 0x3C;
	alto = (byte >> 6) & 3;
	baixo = byte & 3;
	return (centro | (baixo << 6) | alto);
}
