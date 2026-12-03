void	record_bounds(int a, int b, int c, int *baixo, int *alto)
{
	*baixo = a;
	*alto = a;
	if (b < *baixo)
		*baixo = b;
	if (c < *baixo)
		*baixo = c;
	if (b > *alto)
		*alto = b;
	if (c > *alto)
		*alto = c;
}
