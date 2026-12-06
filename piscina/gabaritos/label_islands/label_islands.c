#include <unistd.h>

struct map
{
    char **rows;
    int height;
    int width;
};

static void flood(struct map map, int row, int col, char label)
{
    if (row < 0 || row >= map.height || col < 0 || col >= map.width)
        return;
    if (map.rows[row][col] != '#')
        return;
    map.rows[row][col] = label;
    flood(map, row - 1, col, label);
    flood(map, row + 1, col, label);
    flood(map, row, col - 1, label);
    flood(map, row, col + 1, label);
}

int main(int argc, char **argv)
{
    if (argc == 1)
        return 0;
    struct map map = {argv + 1, argc - 1, 0};
    char label = '1';

    while (map.rows[0][map.width])
        map.width++;
    int row = 0;

    while (row < map.height)
    {
        int col = 0;

        while (col < map.width)
        {
            if (map.rows[row][col] == '#')
                flood(map, row, col, label++);
            col++;
        }
        write(1, map.rows[row], map.width);
        write(1, "\n", 1);
        row++;
    }
    return 0;
}
