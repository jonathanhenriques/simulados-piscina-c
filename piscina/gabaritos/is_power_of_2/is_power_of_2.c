int	is_power_of_2(unsigned int valor)
{
	return (valor && (!(valor & (valor - 1))));
}
