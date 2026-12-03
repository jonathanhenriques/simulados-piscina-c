void	mask_bracket_digits(char *texto)
{
	int	dentro;

	dentro = 0;
	while (*texto)
	{
		if (*texto == '[')
			dentro = 1;
		else if (*texto == ']')
			dentro = 0;
		else if (dentro && *texto >= '0' && *texto <= '9')
			*texto = '*';
		texto++;
	}
}
