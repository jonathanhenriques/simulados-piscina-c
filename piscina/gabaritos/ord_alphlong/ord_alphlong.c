#include <unistd.h>

struct s_word
{
  char *start;
  size_t len;
};

int	main(int argc, char **argv)
{
	char			*s;
	struct s_word	words[64];
	int				n;
	char			*start;
	int				i;
	struct s_word	item;
	int				j;

	if (argc == 2)
	{
		s = argv[1];
		n = 0;
		while (*s)
		{
			while (((*s) == ' ') || ((*s) == '\t'))
				++s;
			if (!(*s))
				break ;
			start = s;
			while (((*s) && ((*s) != ' ')) && ((*s) != '\t'))
				++s;
			words[n++] = (struct s_word){start, (size_t)(s - start)};
		}
		i = 1;
		while (i < n)
		{
			item = words[i];
			j = i;
			while ((j > 0) && (words[j - 1].len < item.len))
			{
				words[j] = words[j - 1];
				--j;
			}
			words[j] = item;
			++i;
		}
		i = 0;
		while (i < n)
		{
			item = words[i];
			if (i)
				write(1, "/", 1);
			write(1, item.start, item.len);
			++i;
		}
	}
	write(1, "\n", 1);
	return (0);
}
