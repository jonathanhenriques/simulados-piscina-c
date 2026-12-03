int	drop_sum_by_three(int n)
{
	if (n <= 0)
		return (0);
	return (n + drop_sum_by_three(n - 3));
}
