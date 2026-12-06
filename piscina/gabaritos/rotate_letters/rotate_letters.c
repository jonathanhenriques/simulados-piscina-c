void rotate_letters(char *text, unsigned int shift)
{
    while (*text)
    {
        if (*text >= 'a' && *text <= 'z')
            *text = 'a' + (*text - 'a' + shift) % 26;
        else if (*text >= 'A' && *text <= 'Z')
            *text = 'A' + (*text - 'A' + shift) % 26;
        text++;
    }
}
