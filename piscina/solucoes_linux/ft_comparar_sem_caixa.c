int ft_comparar_sem_caixa(const char *a, const char *b)
{
    for (;; a++, b++) {
        unsigned char x = *a, y = *b;
        if (x >= 'A' && x <= 'Z')
            x += 'a' - 'A';
        if (y >= 'A' && y <= 'Z')
            y += 'a' - 'A';
        if (x != y)
            return (x > y) - (y > x);
        if (!x)
            return 0;
    }
}
