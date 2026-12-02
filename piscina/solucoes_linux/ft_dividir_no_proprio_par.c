void ft_dividir_no_proprio_par(int *valor, int *divisor)
{
    int n = *valor;
    int d = *divisor;
    *valor = n / d;
    *divisor = n % d;
}
