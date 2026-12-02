unsigned int ft_contar_trocas_de_caixa(const char *s)
{
    unsigned total = 0;
    int anterior = 0;
    for (; *s; s++) {
        int caixa = *s >= 'A' && *s <= 'Z' ? 1 : *s >= 'a' && *s <= 'z' ? 2 : 0;
        if (anterior && caixa && anterior != caixa)
            total++;
        anterior = caixa;
    }
    return total;
}
