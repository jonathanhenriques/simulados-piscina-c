#include <unistd.h>

static void match_jumps(const char *code, unsigned int *jump)
{
    unsigned int open[4096];
    unsigned int depth = 0;

    unsigned int i = 0;

    while (code[i])
    {
        if (code[i] == '[')
            open[depth++] = i;
        else if (code[i] == ']')
        {
            unsigned int start = open[--depth];

            jump[start] = i;
            jump[i] = start;
        }
        i++;
    }
}

int main(int argc, char **argv)
{
    if (argc != 2)
        return 0;
    const char *code = argv[1];
    unsigned char cells[256] = {0};
    unsigned int jump[4096];
    unsigned char position = 0;

    match_jumps(code, jump);
    unsigned int i = 0;

    while (code[i])
    {
        char command = code[i];

        if (command == '>')
            position++;
        else if (command == '<')
            position--;
        else if (command == '+')
            cells[position]++;
        else if (command == '-')
            cells[position]--;
        else if (command == '.')
            write(1, cells + position, 1);
        else if (command == ',')
            cells[position] = 0;
        else if ((command == '[' && !cells[position])
            || (command == ']' && cells[position]))
            i = jump[i];
        i++;
    }
    return 0;
}
