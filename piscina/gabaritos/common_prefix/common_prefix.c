unsigned int	common_prefix(const char *a, const char *b)
{
	unsigned int	n;

	n = 0;
	while (a[n] && (a[n] == b[n]))
		n++;
	return (n);
}
