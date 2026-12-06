void alphabet_mirror(char *text)
{
    while (*text)
    {
        if (*text >= 'A' && *text <= 'Z')
            *text = 'Z' - (*text - 'A');
        else if (*text >= 'a' && *text <= 'z')
            *text = 'z' - (*text - 'a');
        text++;
    }
}
