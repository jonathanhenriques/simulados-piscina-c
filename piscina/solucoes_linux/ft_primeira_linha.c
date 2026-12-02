#include <unistd.h>

int main(void)
{
    char caractere;

    while (read(0, &caractere, 1) == 1) {
        write(1, &caractere, 1);
        if (caractere == '\n')
            break;
    }
    return 0;
}
