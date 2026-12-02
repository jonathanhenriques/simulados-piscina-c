unsigned int ft_maior_bloco(const char *s)
{
    unsigned atual = 0, maior = 0;
    char anterior = 0;
    for (; *s; s++) {
        atual = *s == anterior ? atual + 1 : 1;
        anterior = *s;
        if (atual > maior)
            maior = atual;
    }
    return maior;
}
