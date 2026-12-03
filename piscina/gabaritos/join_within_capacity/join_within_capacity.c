unsigned int	join_within_capacity(char *dest, const char *src, unsigned int capacidade)
{
	unsigned int	atual;
	unsigned int	copiados;

	atual = 0;
	copiados = 0;
	while (dest[atual])
		atual++;
	while (src[copiados] && ((atual + 1) < capacidade))
		dest[atual++] = src[copiados++];
	dest[atual] = 0;
	return (copiados);
}
