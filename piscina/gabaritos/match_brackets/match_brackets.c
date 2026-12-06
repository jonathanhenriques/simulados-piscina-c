int match_brackets(const char *text)
{
    char stack[512];
    unsigned int depth = 0;

    const char *p = text;

    while (*p)
    {
        if (*p == '(')
            stack[depth++] = ')';
        else if (*p == '[')
            stack[depth++] = ']';
        else if (*p == '{')
            stack[depth++] = '}';
        else if (*p == ')' || *p == ']' || *p == '}')
        {
            if (depth == 0 || stack[--depth] != *p)
                return 0;
        }
        p++;
    }
    return depth == 0;
}
