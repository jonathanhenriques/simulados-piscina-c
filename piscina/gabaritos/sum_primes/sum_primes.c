static int is_prime(int n)
{
    int divisor = 2;

    while (divisor <= n / divisor)
    {
        if (n % divisor == 0)
            return 0;
        divisor++;
    }
    return 1;
}

int sum_primes(int n)
{
    int candidate = 2;
    int sum = 0;

    while (candidate <= n)
    {
        if (is_prime(candidate))
            sum += candidate;
        candidate++;
    }
    return sum;
}
