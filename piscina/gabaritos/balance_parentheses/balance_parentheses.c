int	balance_parentheses(const char *s)
{
	int	abertos;

	abertos = 0;
	while (*s)
	{
		if ((*s) == '(')
			abertos++;
		if (((*s) == ')') && ((--abertos) < 0))
			return (0);
		s++;
	}
	return (abertos == 0);
}
