unsigned int greatest_common_divisor(unsigned int a, unsigned int b)
{
    while (b)
    {
        unsigned int remainder = a % b;

        a = b;
        b = remainder;
    }
    return a;
}
