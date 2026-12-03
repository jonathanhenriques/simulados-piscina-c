int	ft_str_is_printable(const char *texto)
{
	while (*texto)
	{
		if ((((unsigned char)(*texto)) < 33) || (((unsigned char)(*texto)) > 126))
			return (0);
		++texto;
	}
	return (1);
}
