static int	segmento_igual(const char *segmento, const char *alvo)
{
	while (*segmento && *segmento != '/' && *segmento == *alvo)
	{
		segmento++;
		alvo++;
	}
	return (!*alvo && (!*segmento || *segmento == '/'));
}

int	find_path_segment(const char *rota, const char *alvo)
{
	int	i;

	if (!*alvo)
		return (-1);
	i = 0;
	while (rota[i])
	{
		if (rota[i] != '/' && segmento_igual(rota + i, alvo))
			return (i);
		while (rota[i] && rota[i] != '/')
			i++;
		if (rota[i] == '/')
			i++;
	}
	return (-1);
}
