void ft_reduzir_fracao(int *numerador, int *denominador)
{
    int a = *numerador < 0 ? -*numerador : *numerador,
        b = *denominador < 0 ? -*denominador : *denominador;
    while (b) {
        int resto = a % b;
        a = b;
        b = resto;
    }
    if (*denominador < 0)
        a = -a;
    *numerador /= a;
    *denominador /= a;
}
