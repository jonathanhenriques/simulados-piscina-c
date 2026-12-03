#include <stddef.h>

int	shared_tail_length(const char *a, const char *b)
{
	size_t	fim_a;
	size_t	fim_b;
	int		n;

	fim_a = 0;
	while (a[fim_a])
		fim_a++;
	fim_b = 0;
	while (b[fim_b])
		fim_b++;
	n = 0;
	while (fim_a > 0 && fim_b > 0 && a[fim_a - 1] == b[fim_b - 1])
	{
		fim_a--;
		fim_b--;
		n++;
	}
	return (n);
}
