#include <unistd.h>

int main(void)
{
    write(1, "##\n####\n######\n", 15);
    return 0;
}
