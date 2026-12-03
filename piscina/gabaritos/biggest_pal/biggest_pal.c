#include <unistd.h>

int	main(int argc, char **argv)
{
	char	*s;
	int		len;
	int		start;
	int		best;
	int		i;
	int		j;
	int		left;
	int		right;

	if (argc == 2)
	{
		s = argv[1];
		len = 0;
		start = 0;
		best = 0;
		while (s[len])
			++len;
		i = 0;
		while (i < len)
		{
			j = i + best;
			while (j < len)
			{
				left = i;
				right = j;
				while ((left < right) && (s[left] == s[right]))
				{
					++left;
					--right;
				}
				if (left >= right)
				{
					start = i;
					best = (j - i) + 1;
				}
				++j;
			}
			++i;
		}
		write(1, s + start, (size_t)best);
	}
	write(1, "\n", 1);
	return (0);
}
