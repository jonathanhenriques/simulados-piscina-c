#include <unistd.h>

void ft_mostrar_texto_entre_barras(const char *texto)
{
    write(1, "|", 1);
    while (*texto)
        write(1, texto++, 1);
    write(1, "|", 1);
}
