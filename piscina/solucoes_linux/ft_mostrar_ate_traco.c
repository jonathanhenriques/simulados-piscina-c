#include <unistd.h>

void ft_mostrar_ate_traco(const char *texto)
{
    while (*texto != '\0' && *texto != '-') {
        write(1, texto, 1);
        texto++;
    }
}
