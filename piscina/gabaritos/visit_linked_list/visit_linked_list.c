#include "item.h"

void visit_linked_list(struct s_item *start, void (*visit)(int *))
{
    while (start)
    {
        visit(&start->valor);
        start = start->proximo;
    }
}
