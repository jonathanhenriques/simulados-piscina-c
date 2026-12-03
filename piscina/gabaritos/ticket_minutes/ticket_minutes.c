static int	dois_digitos(const char *texto)
{
	if (texto[0] < '0' || texto[0] > '9'
		|| texto[1] < '0' || texto[1] > '9')
		return (-1);
	return ((texto[0] - '0') * 10 + texto[1] - '0');
}

int	ticket_minutes(const char *texto)
{
	int	n;
	int	horas;
	int	minutos;

	n = 0;
	while (n < 5 && texto[n])
		n++;
	if (n != 5 || texto[n] || texto[2] != ':')
		return (-1);
	horas = dois_digitos(texto);
	minutos = dois_digitos(texto + 3);
	if (horas < 0 || horas > 23 || minutos < 0 || minutos > 59)
		return (-1);
	return (horas * 60 + minutos);
}
