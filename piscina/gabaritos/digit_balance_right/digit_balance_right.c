int	digit_balance_right(int numero)
{
	int	sinal;
	int	saldo;

	sinal = 1;
	saldo = 0;
	while (numero > 0)
	{
		saldo += sinal * (numero % 10);
		numero /= 10;
		sinal = -sinal;
	}
	return (saldo);
}
