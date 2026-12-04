from .base import Lista

lista = Lista("C05")
f = lista.funcao

for nome, titulo, nivel, topico, pt, en, corpo in (
    ("factorial_loop", "Calcular fatorial com while", "easy", "whiles",
     "Use um while", "Use a while loop", """
     int result = 1;

     if (n < 0 || n > 12)
         return 0;
     while (n > 1)
         result *= n--;
     return result;
     """),
    ("factorial_recursive", "Calcular fatorial com recursão", "medium", "recursao",
     "Use uma chamada recursiva", "Use recursion", """
     if (n < 0 || n > 12)
         return 0;
     if (n <= 1)
         return 1;
     return n * factorial_recursive(n - 1);
     """),
):
    f(nome, titulo, nivel, topico + " variaveis classicas",
      pt + " para calcular n!. Para n igual a zero, retorne 1. Para valores fora de 0 a 12, retorne 0.",
      en + " to compute n!. For n equal to zero, return 1. Outside 0 through 12, return 0.",
      "int @(int n)", 'printf("%d", @(atoi(argv[1])));',
      [(("4",), "24"), (("0",), "1"), (("-3",), "0"), (("12",), "479001600"), (("13",), "0")], corpo)

for nome, titulo, nivel, topico, pt, en, corpo in (
    ("power_loop", "Calcular potência com while", "easy", "whiles", "Use um while", "Use a while loop", """
    int result = 1;

    if (exponent < 0)
        return 0;
    while (exponent > 0)
    {
        result *= base;
        exponent--;
    }
    return result;
    """),
    ("power_recursive", "Calcular potência com recursão", "medium", "recursao",
     "Use recursão", "Use recursion", """
     if (exponent < 0)
         return 0;
     if (exponent == 0)
         return 1;
     return base * power_recursive(base, exponent - 1);
     """),
):
    f(nome, titulo, nivel, topico + " variaveis classicas",
      pt + " para retornar base elevada a exponent. Retorne 0 para expoente negativo e 1 para expoente zero. As potências intermediárias cabem em int e o maior expoente testado é 30.",
      en + " to compute base raised to exponent. Return 0 for negative exponents and 1 for zero. Intermediate powers fit int and the largest exponent tested is 30.",
      "int @(int base, int exponent)", 'printf("%d", @(atoi(argv[1]), atoi(argv[2])));',
      [(("2", "5"), "32"), (("-3", "3"), "-27"), (("0", "0"), "1"), (("3", "-1"), "0"), (("0", "4"), "0")],
      corpo)

f("fibonacci_term", "Encontrar um termo de Fibonacci", "medium", "recursao classicas",
  "Retorne o termo de índice n, começando por F(0) = 0 e F(1) = 1. Os demais são a soma dos dois anteriores. Retorne -1 para índice negativo. Os índices válidos vão até 20.",
  "Return term n of Fibonacci, starting with F(0) = 0 and F(1) = 1. Every later term is the sum of the previous two. Return -1 for negative indices. The largest valid index is 20.",
  "int @(int n)", 'printf("%d", @(atoi(argv[1])));',
  [(("6",), "8"), (("0",), "0"), (("1",), "1"), (("-1",), "-1"), (("20",), "6765")],
  """
  if (n < 0)
      return -1;
  if (n < 2)
      return n;
  return fibonacci_term(n - 1) + fibonacci_term(n - 2);
  """)

f("exact_square_root", "Encontrar a raiz quadrada inteira exata", "medium", "whiles classicas condicoes",
  "Retorne a raiz quadrada inteira de n se ela for exata. Para números negativos ou sem raiz inteira, retorne -1.",
  "Return the integer square root of n if it is exact. Return -1 for negative values or non-squares.",
  "int @(int n)", 'printf("%d", @(atoi(argv[1])));',
  [(("49",), "7"), (("48",), "-1"), (("0",), "0"), (("-1",), "-1"), (("2147395600",), "46340")],
  """
  int x = 1;

  if (n == 0)
      return 0;
  while (x <= n / x)
  {
      if (x * x == n)
          return x;
      x++;
  }
  return -1;
  """)

PRIMO = """
int divisor = 2;

if (n < 2)
    return 0;
while (divisor <= n / divisor)
{
    if (n % divisor == 0)
        return 0;
    divisor++;
}
return 1;
"""

f("is_prime_number", "Verificar se um inteiro é primo", "medium", "whiles classicas condicoes",
  "Retorne 1 se n for primo. Retorne 0 nos demais casos, incluindo todos os inteiros menores que 2.",
  "Return 1 if n is prime and 0 otherwise, including all integers smaller than 2.",
  "int @(int n)", 'printf("%d", @(atoi(argv[1])));',
  [(("11",), "1"), (("9",), "0"), (("1",), "0"), (("2",), "1"), (("-7",), "0"), (("2147483647",), "1")],
  PRIMO)

f("prime_at_or_above", "Encontrar um primo a partir do limite", "medium", "whiles classicas condicoes",
  "Retorne o menor primo maior ou igual a n. O parâmetro está entre -100 e 1000000.",
  "Return the smallest prime greater than or equal to n. The input ranges from -100 to 1000000.",
  "int @(int n)", 'printf("%d", @(atoi(argv[1])));',
  [(("14",), "17"), (("17",), "17"), (("-8",), "2"), (("100",), "101"), (("25",), "29")],
  """
  if (n < 2)
      n = 2;
  while (!prime(n))
      n++;
  return n;
  """, auxiliares="static int prime(int n)\n{\n" + "\n".join("    " + linha for linha in PRIMO.strip().splitlines()) + "\n}")

f("count_queen_layouts", "Contar posições das rainhas", "hard", "recursao vetores",
  "Conte quantas maneiras existem de colocar n rainhas em um tabuleiro n por n. Nenhum par pode compartilhar linha, coluna ou diagonal. Conte separadamente as disposições obtidas por rotação ou reflexão. O valor de n vai de 1 a 8.",
  "Count arrangements of n queens on an n by n board with no shared row, column, or diagonal. Count rotations and reflections separately. n ranges from 1 to 8.",
  "int @(int n)", 'printf("%d", @(atoi(argv[1])));',
  [(("4",), "2"), (("2",), "0"), (("1",), "1"), (("5",), "10"), (("8",), "92")],
  """
  int columns[8];

  return place(columns, n, 0);
  """, auxiliares="""
  static int safe_column(const int *columns, int row, int col)
  {
      int r = 0;

      while (r < row)
      {
          int delta = columns[r] - col;

          if (delta == 0 || delta == row - r || delta == r - row)
              return 0;
          r++;
      }
      return 1;
  }

  static int place(int *columns, int n, int row)
  {
      int count = 0;
      int col = 0;

      if (row == n)
          return 1;
      while (col < n)
      {
          if (safe_column(columns, row, col))
          {
              columns[row] = col;
              count += place(columns, n, row + 1);
          }
          col++;
      }
      return count;
  }
  """)


v = lista.variacao
for original, nome, titulo, pt, en, exemplos, mudancas in (
    ("factorial_loop", "double_factorial_loop", "Calcular fatorial duplo com while",
     "Use um while para multiplicar n por n-2, n-4 e assim por diante, enquanto os termos forem positivos. Para n igual a 0 ou 1, retorne 1. Fora de 0 a 19, retorne 0.",
     "Use a while loop to multiply n by n-2, n-4, and so on while the factors are positive. Return 1 for 0 or 1 and 0 outside 0 through 19.",
     (("6", "48"), ("7", "105"), ("0", "1"), ("-1", "0"), ("20", "0")),
     (("n > 12", "n > 19"), ("while (n > 1)\n        result *= n--;", "while (n > 1)\n    {\n        result *= n;\n        n -= 2;\n    }"))),
    ("factorial_recursive", "double_factorial_recursive", "Calcular fatorial duplo com recursão",
     "Use recursão para multiplicar n pelos menores inteiros positivos de mesma paridade. Para n igual a 0 ou 1, retorne 1. Fora de 0 a 19, retorne 0.",
     "Use recursion to multiply n by the smaller positive integers of the same parity. Return 1 for 0 or 1 and 0 outside 0 through 19.",
     (("5", "15"), ("8", "384"), ("1", "1"), ("19", "654729075"), ("20", "0")),
     (("n > 12", "n > 19"), ("n - 1", "n - 2"))),
):
    v(original, nome, titulo, pt, en, [((arg,), resultado) for arg, resultado in exemplos], mudancas=mudancas)

for nome, titulo, nivel, pt, en, topico, corpo in (
    ("two_power_loop", "Calcular uma potência de dois com while", "easy",
     "Use um while", "Use a while loop", "whiles",
     "unsigned int value = 1;\n\nwhile (n > 0)\n{\n    value *= 2;\n    n--;\n}\nreturn value;"),
    ("two_power_recursive", "Calcular uma potência de dois com recursão", "medium",
     "Use recursão", "Use recursion", "recursao",
     "if (n == 0)\n    return 1;\nreturn 2 * two_power_recursive(n - 1);"),
):
    f(nome, titulo, nivel, topico + " variaveis classicas",
      pt + " para retornar 2 elevado a n. O expoente está entre 0 e 31.",
      en + " to return 2 raised to n. The exponent ranges from 0 through 31.",
      "unsigned int @(unsigned int n)", 'printf("%u", @((unsigned int)atoi(argv[1])));',
      [(("0",), "1"), (("5",), "32"), (("1",), "2"), (("31",), "2147483648")], corpo)

v("fibonacci_term", "lucas_term", "Encontrar um termo da sequência de Lucas",
  "Retorne o termo de índice n. Use L(0) = 2, L(1) = 1 e some os dois termos anteriores a partir de L(2). Para índice negativo, retorne -1. Os índices válidos vão até 20.",
  "Return term n with L(0) = 2, L(1) = 1, and each later term the sum of the preceding two. Return -1 for negative indices. The largest valid index is 20.",
  [(("5",), "11"), (("0",), "2"), (("1",), "1"), (("-1",), "-1"), (("20",), "15127")],
  mudancas=(("if (n < 2)\n        return n;", "if (n == 0)\n        return 2;\n    if (n == 1)\n        return 1;"),))

v("exact_square_root", "integer_square_floor", "Encontrar a raiz quadrada arredondada para baixo",
  "Retorne o maior inteiro não negativo cujo quadrado seja menor ou igual a n. Para n negativo, retorne -1.",
  "Return the largest nonnegative integer whose square is at most n. Return -1 for negative n.",
  [(("49",), "7"), (("48",), "6"), (("0",), "0"), (("-1",), "-1"), (("2147483647",), "46340")],
  mudancas=(("if (n == 0)\n        return 0;", "if (n < 0)\n        return -1;"),
           ("while (x <= n / x)\n    {\n        if (x * x == n)\n            return x;\n        x++;\n    }\n    return -1;",
            "while (x <= n / x)\n        x++;\n    return x - 1;")))

v("is_prime_number", "is_composite_number", "Verificar se um inteiro é composto",
  "Retorne 1 se n for maior que 1 e tiver algum divisor positivo além de 1 e dele mesmo. Retorne 0 nos demais casos.",
  "Return 1 if n is greater than 1 and has a positive divisor other than 1 and itself. Otherwise return 0.",
  [(("11",), "0"), (("9",), "1"), (("1",), "0"), (("2",), "0"), (("-7",), "0"), (("49",), "1")],
  mudancas=(("n % divisor == 0)\n            return 0;", "n % divisor == 0)\n            return 1;"), ("    return 1;\n}", "    return 0;\n}")))

v("prime_at_or_above", "previous_prime", "Encontrar o último primo antes do limite",
  "Retorne o maior primo estritamente menor que n. Se nenhum existir, retorne 0. O parâmetro está entre -100 e 1000000.",
  "Return the largest prime strictly below n. If there is none return 0. Input ranges from -100 to 1000000.",
  [(("17",), "13"), (("18",), "17"), (("2",), "0"), (("3",), "2"), (("-10",), "0")],
  mudancas=(("if (n < 2)\n        n = 2;\n    while (!prime(n))\n        n++;", "if (n <= 2)\n        return 0;\n    n--;\n    while (!prime(n))\n        n--;"),))

v("count_queen_layouts", "count_corner_queen_layouts", "Contar disposições com uma rainha no canto",
  "Conte as disposições de n rainhas que não compartilham linha, coluna ou diagonal num tabuleiro n por n. Uma rainha deve ficar no canto superior esquerdo. O valor de n vai de 1 a 8.",
  "Count arrangements of n queens with no shared row, column or diagonal on an n by n board. One queen must occupy the upper-left corner. n ranges from 1 through 8.",
  [(("1",), "1"), (("2",), "0"), (("4",), "0"), (("5",), "2"), (("8",), "4")],
  mudancas=(("int columns[8];\n\n    return place(columns, n, 0);", "int columns[8] = {0};\n\n    return place(columns, n, 1);"),))
