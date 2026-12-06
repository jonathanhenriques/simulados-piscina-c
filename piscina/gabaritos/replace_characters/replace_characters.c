unsigned int replace_characters(char *text, char from, char to)
{
    unsigned int count = 0;

    while (*text)
    {
        if (*text == from)
        {
            *text = to;
            count++;
        }
        text++;
    }
    return count;
}
