void invert_letter_case(char *text)
{
    while (*text)
    {
        if (*text >= 'a' && *text <= 'z')
            *text = 'A' + (*text - 'a');
        else if (*text >= 'A' && *text <= 'Z')
            *text = 'a' + (*text - 'A');
        text++;
    }
}
