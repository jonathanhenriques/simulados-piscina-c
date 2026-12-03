int	last_digit(const char *s)
{
	int	ultimo;

	ultimo = -1;
	while (*s)
	{
		if (((*s) >= '0') && ((*s) <= '9'))
			ultimo = (*s) - '0';
		s++;
	}
	return (ultimo);
}
