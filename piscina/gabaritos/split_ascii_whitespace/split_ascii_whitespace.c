#include <stdlib.h>

static int whitespace(char c)
{
    return c == ' ' || (c >= '\t' && c <= '\r');
}

static const char *skip_whitespace(const char *p)
{
    while (whitespace(*p))
        p++;
    return p;
}

static size_t word_length(const char *p)
{
    size_t length = 0;

    while (p[length] && !whitespace(p[length]))
        length++;
    return length;
}

static size_t count_words(const char *p)
{
    size_t count = 0;

    p = skip_whitespace(p);
    while (*p)
    {
        p = skip_whitespace(p + word_length(p));
        count++;
    }
    return count;
}

static char *copy_word(const char *word, size_t length)
{
    char *copy = malloc(length + 1);
    size_t i = 0;

    if (!copy)
        return NULL;
    while (i < length)
    {
        copy[i] = word[i];
        i++;
    }
    copy[i] = '\0';
    return copy;
}

char **split_ascii_whitespace(const char *text)
{
    size_t count = count_words(text);
    char **words = malloc((count + 1) * sizeof(*words));
    const char *word = skip_whitespace(text);
    size_t i = 0;

    if (!words)
        return NULL;
    while (i < count)
    {
        size_t length = word_length(word);

        words[i] = copy_word(word, length);
        if (!words[i])
        {
            while (i > 0)
                free(words[--i]);
            free(words);
            return NULL;
        }
        word = skip_whitespace(word + length);
        i++;
    }
    words[i] = NULL;
    return words;
}
