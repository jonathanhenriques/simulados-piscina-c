#include <unistd.h>

void ft_alfabeto_reverso_alternado(void)
{
    char letra = 'z';
    int maiuscula = 1;

    while (letra >= 'a') {
        char saida = letra;

        if (maiuscula)
            saida = letra - 'a' + 'A';
        write(1, &saida, 1);
        maiuscula = !maiuscula;
        letra--;
    }
}
