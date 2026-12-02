#include <unistd.h>

static void escrever_decimal(unsigned valor)
{
    char digito;
    if (valor >= 10)
        escrever_decimal(valor / 10);
    digito = '0' + valor % 10;
    write(1, &digito, 1);
}

int main(void)
{
    char buf[256];
    ssize_t tamanho;
    unsigned total = 0;
    while ((tamanho = read(0, buf, sizeof buf)) > 0) {
        for (ssize_t i = 0; i < tamanho; i++)
            total += buf[i] == '\n';
    }
    escrever_decimal(total);
    write(1, "\n", 1);
    return 0;
}
