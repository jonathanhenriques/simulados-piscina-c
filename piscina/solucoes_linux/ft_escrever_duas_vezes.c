#include <unistd.h>

void ft_escrever_duas_vezes(char caractere)
{
    write(1, &caractere, 1);
    write(1, &caractere, 1);
}
