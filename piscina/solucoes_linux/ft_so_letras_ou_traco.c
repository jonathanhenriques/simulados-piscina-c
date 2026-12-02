int ft_so_letras_ou_traco(const char *texto)
{
    if (!*texto)
        return 0;
    for (; *texto; texto++) {
        char c = *texto;
        if (!((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || c == '-'))
            return 0;
    }
    return 1;
}
