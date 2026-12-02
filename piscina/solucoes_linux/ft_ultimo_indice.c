int ft_ultimo_indice(const char *texto, char alvo)
{
    int ultimo = -1;
    int i = 0;

    while (texto[i]) {
        if (texto[i] == alvo)
            ultimo = i;
        i++;
    }
    return ultimo;
}
