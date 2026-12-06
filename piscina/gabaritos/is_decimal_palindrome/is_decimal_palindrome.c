int is_decimal_palindrome(int n)
{
    int remaining = n;
    long long reversed = 0;

    if (n < 0)
        return 0;
    while (remaining)
    {
        reversed = 10 * reversed + remaining % 10;
        remaining /= 10;
    }
    return reversed == n;
}
