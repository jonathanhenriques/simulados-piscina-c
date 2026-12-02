void ft_trocar_valores(int *a, int *b)
{
    int temporario = *a;

    *a = *b;
    *b = temporario;
}
