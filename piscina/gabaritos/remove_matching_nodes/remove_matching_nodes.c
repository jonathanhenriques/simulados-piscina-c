#include <stdlib.h>
#include "item.h"

void remove_matching_nodes(struct s_item **head, int target)
{
    while (*head)
    {
        struct s_item *node = *head;

        if (node->valor == target)
        {
            *head = node->proximo;
            free(node);
        }
        else
            head = &node->proximo;
    }
}
