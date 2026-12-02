void ft_trocar_extremos(char *s)
{
    if (!*s)
        return;
    char *fim = s;
    while (fim[1])
        fim++;
    char tmp = *s;
    *s = *fim;
    *fim = tmp;
}
