void ft_titular_por_hifen(char *texto)
{
    int inicio = 1;
    for (; *texto; texto++) {
        if (inicio && *texto >= 'a' && *texto <= 'z')
            *texto += 'A' - 'a';
        if (!inicio && *texto >= 'A' && *texto <= 'Z')
            *texto += 'a' - 'A';
        inicio = *texto == '-';
    }
}
