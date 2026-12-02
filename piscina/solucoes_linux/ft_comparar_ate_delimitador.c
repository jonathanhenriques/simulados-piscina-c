int ft_comparar_ate_delimitador(const char *a, const char *b, char delimitador)
{
    for (;; a++, b++) {
        unsigned char x = *a == delimitador ? 0 : *a, y = *b == delimitador ? 0 : *b;
        if (x != y)
            return (x > y) - (y > x);
        if (!x)
            return 0;
    }
}
