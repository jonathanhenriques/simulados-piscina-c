int ft_aplicar_transformacao(int valor, int (*transformar)(int))
{
    return transformar(valor);
}
