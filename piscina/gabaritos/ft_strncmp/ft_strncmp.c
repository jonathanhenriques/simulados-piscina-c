int	ft_strncmp(const char *a, const char *b, unsigned int n)
{
	while (n > 0 && *a && *a == *b)
	{
		a++;
		b++;
		n--;
	}
	if (n == 0 || *a == *b)
		return (0);
	if ((unsigned char)*a < (unsigned char)*b)
		return (-1);
	return (1);
}
