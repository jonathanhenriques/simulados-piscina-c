unsigned int ft_caminhos_degraus(unsigned int n)
{
    return n < 2 ? 1 : ft_caminhos_degraus(n - 1) + ft_caminhos_degraus(n - 2);
}
