static int	contar(int distancia, int aceita_tres)
{
	int	total;

	if (distancia == 0)
		return (1);
	total = contar(distancia - 1, 1);
	if (aceita_tres && distancia >= 3)
		total += contar(distancia - 3, 0);
	return (total);
}

int	count_courier_routes(int distancia)
{
	return (contar(distancia, 1));
}
