void	sequence_deltas(int *v, int n)
{
	while (n > 1)
	{
		n--;
		v[n] -= v[n - 1];
	}
}
