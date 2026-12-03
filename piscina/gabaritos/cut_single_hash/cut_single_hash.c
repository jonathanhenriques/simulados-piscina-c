void	cut_single_hash(char *texto)
{
	while (*texto)
	{
		if (*texto == '#')
		{
			if (texto[1] != '#')
			{
				*texto = '\0';
				return ;
			}
			texto++;
		}
		texto++;
	}
}
