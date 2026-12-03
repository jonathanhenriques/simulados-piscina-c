int	align_shifted_pulses(int a, int b, int deslocamento)
{
	int	t;

	t = 0;
	while (t <= 1000)
	{
		if ((t + deslocamento) % b == 0)
			return (t);
		t += a;
	}
	return (-1);
}
