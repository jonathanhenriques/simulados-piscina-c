int	square_side_after(int area)
{
	int	lado;

	lado = 0;
	while (lado * lado <= area)
		lado++;
	return (lado);
}
