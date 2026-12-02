#include <unistd.h>

int main(int argc, char **argv)
{
    if (argc == 2) {
        const char *inicio = argv[1];
        const char *fim = inicio;

        while (*fim != '\0')
            fim++;
        while (fim != inicio) {
            fim--;
            write(1, fim, 1);
        }
    }
    write(1, "\n", 1);
    return 0;
}
