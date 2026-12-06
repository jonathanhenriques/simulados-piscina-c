#include <unistd.h>

static int search(const unsigned int *graph, int first, int current,
                  unsigned int visited, int length)
{
    int best = 0;

    if (length >= 3 && (graph[current] & (1u << first)))
        best = length;
    int next = first + 1;

    while (next < 8)
    {
        unsigned int bit = 1u << next;

        if ((graph[current] & bit) && !(visited & bit))
        {
            int found = search(graph, first, next, visited | bit, length + 1);

            if (found > best)
                best = found;
        }
        next++;
    }
    return best;
}

int main(int argc, char **argv)
{
    unsigned int graph[8] = {0};
    int best = 0;

    int i = 1;

    while (i < argc)
    {
        int from = argv[i][0] - 'A';
        int to = argv[i][2] - 'A';

        graph[from] |= 1u << to;
        graph[to] |= 1u << from;
        i++;
    }
    int first = 0;

    while (first < 8)
    {
        int found = search(graph, first, first, 1u << first, 1);

        if (found > best)
            best = found;
        first++;
    }
    char output[2] = {'0' + best, '\n'};

    write(1, output, sizeof(output));
    return 0;
}
