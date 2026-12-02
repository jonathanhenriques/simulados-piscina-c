#include <unistd.h>

int main(void)
{
    char caractere;

    while (read(0, &caractere, 1) == 1) {
        if (caractere == '.')
            break;
        write(1, &caractere, 1);
    }
    return 0;
}
