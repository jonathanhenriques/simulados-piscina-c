void	ft_strcat(char *destino, const char *origem)
{
	int	precisa_hifen;

	precisa_hifen = (*destino) && (*origem);
	while (*destino)
		destino++;
	if (precisa_hifen)
		*(destino++) = '-';
	while (*origem)
		*(destino++) = *(origem++);
	*destino = '\0';
}
