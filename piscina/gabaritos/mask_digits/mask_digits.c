int	mask_digits(char *s)
{
	int	total;

	total = 0;
	while (*s)
	{
		if (((*s) >= '0') && ((*s) <= '9'))
		{
			*s = '#';
			total++;
		}
		s++;
	}
	return (total);
}
