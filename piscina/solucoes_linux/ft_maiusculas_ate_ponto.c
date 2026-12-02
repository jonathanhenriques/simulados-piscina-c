void ft_maiusculas_ate_ponto(char *texto)
{
    for (; *texto && *texto != '.'; texto++)
        if (*texto >= 'a' && *texto <= 'z')
            *texto += 'A' - 'a';
}
