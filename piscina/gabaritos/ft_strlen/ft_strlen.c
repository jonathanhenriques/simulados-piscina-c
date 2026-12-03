int	ft_strlen(char *str)
{
	int	total;

	total = 0;
	while (str[total] != '\0')
		total++;
	return (total);
}
