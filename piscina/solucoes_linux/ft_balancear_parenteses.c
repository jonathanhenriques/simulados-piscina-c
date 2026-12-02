int ft_balancear_parenteses(const char *s)
{
    int abertos = 0;
    for (; *s; s++) {
        if (*s == '(')
            abertos++;
        if (*s == ')' && --abertos < 0)
            return 0;
    }
    return abertos == 0;
}
