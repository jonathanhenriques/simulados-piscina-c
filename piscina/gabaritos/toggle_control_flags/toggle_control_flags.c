int	toggle_control_flags(int byte, int mascara)
{
	return (byte ^ (mascara & 0x0F));
}
