#include <stddef.h>
#include "item.h"

struct s_item *sort_linked_list(struct s_item *start, int (*before)(int, int))
{
    struct s_item *sorted = NULL;

    while (start)
    {
        struct s_item *node = start;
        struct s_item **position = &sorted;

        start = start->proximo;
        while (*position && !before(node->valor, (*position)->valor))
            position = &(*position)->proximo;
        node->proximo = *position;
        *position = node;
    }
    return sorted;
}
