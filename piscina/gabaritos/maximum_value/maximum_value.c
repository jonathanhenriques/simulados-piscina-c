int maximum_value(const int *values, unsigned int size)
{
    if (!size)
        return 0;
    int largest = values[0];

    unsigned int i = 1;

    while (i < size)
    {
        if (values[i] > largest)
            largest = values[i];
        i++;
    }
    return largest;
}
