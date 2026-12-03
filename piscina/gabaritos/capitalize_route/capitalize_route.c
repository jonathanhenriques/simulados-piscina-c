void	capitalize_route(char *rota)
{
	int	inicio;

	inicio = 1;
	while (*rota)
	{
		if (inicio && *rota >= 'a' && *rota <= 'z')
			*rota += 'A' - 'a';
		inicio = *rota == '/';
		rota++;
	}
}
