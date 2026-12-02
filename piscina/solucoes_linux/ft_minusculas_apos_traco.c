void ft_minusculas_apos_traco(char *texto)
{
    while (*texto && *texto != '-')
        texto++;
    for (; *texto; texto++)
        if (*texto >= 'A' && *texto <= 'Z')
            *texto += 'a' - 'A';
}
