int	read_lamp_code(const char *codigo)
{
	int	n;
	int	valor;

	n = 0;
	valor = 0;
	while (codigo[n])
	{
		if (n == 8 || (codigo[n] != 'o' && codigo[n] != 'x'))
			return (-1);
		valor *= 2;
		if (codigo[n] == 'x')
			valor++;
		n++;
	}
	if (!n)
		return (-1);
	return (valor);
}
