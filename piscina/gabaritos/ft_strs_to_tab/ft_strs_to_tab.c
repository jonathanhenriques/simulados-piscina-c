#include <stdlib.h>
#include "ft_stock_str.h"

struct s_stock_str	*ft_strs_to_tab(int ac, char **av)
{
	int			i;
	t_stock_str	*tab;
	int			len;
	char		*copy;
	int			j;

	i = 0;
	tab = malloc((sizeof(*tab)) * ((size_t)(ac + 1)));
	if (!tab)
		return (NULL);
	while (i < ac)
	{
		len = 0;
		while (av[i][len])
			++len;
		copy = malloc(((size_t)len) + 1);
		if (!copy)
		{
			while (i > 0)
				free(tab[--i].copy);
			free(tab);
			return (NULL);
		}
		j = 0;
		while (j <= len)
		{
			copy[j] = av[i][j];
			++j;
		}
		tab[i].size = len;
		tab[i].str = av[i];
		tab[i].copy = copy;
		++i;
	}
	tab[i].size = 0;
	tab[i].str = 0;
	tab[i].copy = 0;
	return (tab);
}
