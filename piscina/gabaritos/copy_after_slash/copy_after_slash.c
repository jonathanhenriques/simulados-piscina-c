int	copy_after_slash(char *destino, int capacidade, const char *texto)
{
	int	n;

	if (capacidade <= 0)
		return (0);
	while (*texto && *texto != '/')
		texto++;
	if (*texto == '/')
		texto++;
	n = 0;
	while (n + 1 < capacidade && texto[n])
	{
		destino[n] = texto[n];
		n++;
	}
	destino[n] = '\0';
	return (n);
}
