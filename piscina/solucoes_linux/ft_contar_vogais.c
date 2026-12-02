unsigned int ft_contar_vogais(const char *texto)
{
    unsigned int total = 0;
    char letra;

    while (*texto) {
        letra = *texto++;
        if (letra >= 'A' && letra <= 'Z')
            letra = letra - 'A' + 'a';
        if (letra == 'a' || letra == 'e' || letra == 'i' || letra == 'o' || letra == 'u')
            total++;
    }
    return total;
}
