void	swap_extremes(char *s)
{
	char	*fim;
	char	tmp;

	if (!(*s))
		return ;
	fim = s;
	while (fim[1])
		fim++;
	tmp = *s;
	*s = *fim;
	*fim = tmp;
}
