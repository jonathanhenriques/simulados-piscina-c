#include <stddef.h>

int is_text_palindrome(const char *text)
{
    size_t left = 0;
    size_t right = 0;

    while (text[right])
        right++;
    while (left < right)
    {
        right--;
        if (text[left] != text[right])
            return 0;
        left++;
    }
    return 1;
}
