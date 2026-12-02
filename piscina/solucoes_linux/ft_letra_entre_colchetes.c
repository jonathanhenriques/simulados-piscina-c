#include <unistd.h>

void ft_letra_entre_colchetes(char letra)
{
    char saida[] = {'[', letra, ']'};

    write(1, saida, sizeof saida);
}
