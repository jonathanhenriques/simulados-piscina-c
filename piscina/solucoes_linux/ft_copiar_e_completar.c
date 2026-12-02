void ft_copiar_e_completar(char *destino, const char *origem, unsigned int largura)
{
    while (largura--) {
        *destino++ = *origem ? *origem++ : '.';
    }
    *destino = 0;
}
