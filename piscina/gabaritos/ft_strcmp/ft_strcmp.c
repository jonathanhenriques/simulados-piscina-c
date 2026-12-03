int	ft_strcmp(const char *a, const char *b)
{
	unsigned char	x;
	unsigned char	y;

	while (1)
	{
		x = *a;
		y = *b;
		if ((x >= 'A') && (x <= 'Z'))
			x += 'a' - 'A';
		if ((y >= 'A') && (y <= 'Z'))
			y += 'a' - 'A';
		if (x != y)
			return ((x > y) - (y > x));
		if (!x)
			return (0);
		a++;
		b++;
	}
}
