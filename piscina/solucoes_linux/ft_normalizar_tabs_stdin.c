#include <unistd.h>

int main(void)
{
    char buf[256];
    ssize_t tamanho;
    while ((tamanho = read(0, buf, sizeof buf)) > 0)
        for (ssize_t i = 0; i < tamanho; i++) {
            if (buf[i] == '\t')
                write(1, "  ", 2);
            else
                write(1, buf + i, 1);
        }
    return 0;
}
