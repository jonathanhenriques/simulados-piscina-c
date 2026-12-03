void	rotate_three(int *a, int *b, int *c)
{
	int	primeiro;

	primeiro = *a;
	*a = *b;
	*b = *c;
	*c = primeiro;
}
