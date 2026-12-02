#include <stdlib.h>
#include <unistd.h>

int main(int argc, char **argv)
{
    for (int i = 1; i < argc; i++) {
        int n = atoi(argv[i]);
        char marca = n < 0 ? 'N' : n > 0 ? 'P' : 'Z';
        write(1, &marca, 1);
    }
    write(1, "\n", 1);
    return 0;
}
