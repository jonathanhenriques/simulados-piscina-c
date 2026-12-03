unsigned int	count_words(const char *s)
{
	unsigned int	total;
	int				em_palavra;
	int				letra;

	total = 0;
	em_palavra = 0;
	while (*s)
	{
		letra = ((*s) != ' ') && ((*s) != '\t');
		if (letra && (!em_palavra))
			total++;
		em_palavra = letra;
		s++;
	}
	return (total);
}
