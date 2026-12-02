#include <unistd.h>

void ft_mostrar_prefixo_limitado(const char *texto, unsigned int limite)
{
    while (limite-- && *texto)
        write(1, texto++, 1);
}
