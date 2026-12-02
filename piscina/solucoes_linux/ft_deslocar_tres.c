void ft_deslocar_tres(int *a, int *b, int *c)
{
    int primeiro = *a;
    *a = *b;
    *b = *c;
    *c = primeiro;
}
