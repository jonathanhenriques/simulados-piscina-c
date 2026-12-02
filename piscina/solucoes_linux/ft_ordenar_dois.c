void ft_ordenar_dois(int *primeiro, int *segundo)
{
    if (*primeiro > *segundo) {
        int v = *primeiro;
        *primeiro = *segundo;
        *segundo = v;
    }
}
