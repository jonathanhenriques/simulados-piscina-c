unsigned int	stair_paths(unsigned int n)
{
	if (n < 2)
		return (1);
	return (stair_paths(n - 1) + stair_paths(n - 2));
}
