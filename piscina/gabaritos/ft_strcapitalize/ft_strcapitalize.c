void	ft_strcapitalize(char *texto)
{
	int	inicio;

	inicio = 1;
	while (*texto)
	{
		if ((inicio && ((*texto) >= 'a')) && ((*texto) <= 'z'))
			*texto += 'A' - 'a';
		if (((!inicio) && ((*texto) >= 'A')) && ((*texto) <= 'Z'))
			*texto += 'a' - 'A';
		inicio = (*texto) == '-';
		texto++;
	}
}
