#include <unistd.h>

void ft_mostrar_texto_entre_parenteses(const char *texto)
{
    write(1, "(", 1);
    while (*texto != '\0') {
        write(1, texto, 1);
        texto++;
    }
    write(1, ")", 1);
}
