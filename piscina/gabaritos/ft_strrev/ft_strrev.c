char	*ft_strrev(char *str)
{
	unsigned int	len;
	unsigned int	i;
	char			tmp;

	len = 0;
	while (str[len])
		++len;
	i = 0;
	while (i < (len / 2))
	{
		tmp = str[i];
		str[i] = str[(len - i) - 1];
		str[(len - i) - 1] = tmp;
		++i;
	}
	return (str);
}
