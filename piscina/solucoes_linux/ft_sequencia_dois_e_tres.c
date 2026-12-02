int ft_sequencia_dois_e_tres(int indice)
{
    if (indice < 0)
        return -1;
    int a = 2, b = 3;
    while (indice--) {
        int t = a;
        a = b;
        b += t;
    }
    return a;
}
