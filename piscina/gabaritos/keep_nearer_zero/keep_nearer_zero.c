static long long	distancia(long long valor)
{
	if (valor < 0)
		return (-valor);
	return (valor);
}

int	keep_nearer_zero(int *atual, int candidato)
{
	if (distancia(candidato) >= distancia(*atual))
		return (0);
	*atual = candidato;
	return (1);
}
