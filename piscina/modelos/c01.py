from .base import Lista

lista = Lista("C01")
f = lista.funcao

f("set_to_ten", "Guardar 10 por ponteiro", "easy", "variaveis ponteiros-1",
  "Escreva o valor 10 no int apontado por value.", "Store 10 in the int pointed to by value.",
  "void @(int *value)", 'int n = atoi(argv[1]); @(&n); printf("%d", n);',
  [(("0",), "10"), (("-3",), "10"), (("12",), "10")], "*value = 10;")

f("set_through_two", "Guardar 21 por dois ponteiros", "easy", "ponteiros-2",
  "Escreva 21 no inteiro alcançado por value, que aponta para um ponteiro válido.",
  "Store 21 in the int reached through value, which points to a valid pointer.",
  "void @(int **value)", 'int n = atoi(argv[1]); int *p = &n; @(&p); printf("%d", n);',
  [(("2",), "21"), (("0",), "21"), (("-5",), "21")], "**value = 21;")

f("exchange_ints", "Trocar dois inteiros", "easy", "variaveis ponteiros-2 classicas",
  "Troque os valores apontados por a e b. Os dois ponteiros podem apontar para o mesmo inteiro.",
  "Swap the values pointed to by a and b. Both pointers may refer to the same int.",
  "void @(int *a, int *b)",
  'int a = atoi(argv[1]), b = atoi(argv[2]); @(&a, argc == 4 ? &a : &b); printf("%d %d", a, b);',
  [(("4", "9"), "9 4"), (("-3", "0"), "0 -3"), (("7", "2", "same"), "7 2"), (("5", "5"), "5 5")],
  "int temp = *a;\n\n*a = *b;\n*b = temp;")

f("split_minutes", "Separar horas e minutos", "easy", "variaveis ponteiros-2",
  "Receba um total de minutos não negativo. Guarde as horas inteiras em hours e o restante, de 0 a 59, em minutes.",
  "Given nonnegative total minutes, store the whole hours in hours and the remainder, from 0 to 59, in minutes.",
  "void @(int total, int *hours, int *minutes)",
  'int h = 0, m = 0; @(atoi(argv[1]), &h, &m); printf("%d %d", h, m);',
  [(("125",), "2 5"), (("60",), "1 0"), (("0",), "0 0"), (("17",), "0 17")],
  "*hours = total / 60;\n*minutes = total % 60;")

f("divide_in_place", "Substituir pelos resultados da divisão", "medium", "ponteiros-2",
  "Leia o dividendo em a e o divisor em b. Grave o quociente em a e o resto em b. Os ponteiros são distintos, o divisor é positivo e o dividendo é não negativo.",
  "Read the dividend from a and the divisor from b. Store quotient in a and remainder in b. The pointers are distinct, the divisor is positive, and the dividend is nonnegative.",
  "void @(int *a, int *b)",
  'int a = atoi(argv[1]), b = atoi(argv[2]); @(&a, &b); printf("%d %d", a, b);',
  [(("17", "5"), "3 2"), (("2", "7"), "0 2"), (("0", "2"), "0 0"), (("9", "3"), "3 0")],
  "int remainder = *a % *b;\n\n*a /= *b;\n*b = remainder;")

f("show_text_line", "Exibir um texto com quebra de linha", "easy", "write whiles strings classicas",
  "Escreva o texto recebido até o terminador '\\0' e acrescente uma quebra de linha. Se o texto estiver vazio, escreva só a quebra.",
  "Write the string up to its null terminator, then a newline. For an empty string, write only the newline.",
  "void @(const char *text)", "@(argv[1]);", [(("oi",), "oi\n"), (("",), "\n"), (("a b",), "a b\n")],
  """
  while (*text)
  {
      write(1, text, 1);
      text++;
  }
  write(1, "\\n", 1);
  """, permitidas=("write",), includes="<unistd.h>")

f("text_length", "Medir o comprimento de um texto", "easy", "whiles strings classicas",
  "Retorne o número de caracteres antes do terminador do texto. Uma cadeia vazia tem comprimento zero.",
  "Return the number of characters before the string terminator. An empty string has length zero.",
  "int @(const char *text)", 'printf("%d", @(argv[1]));',
  [(("abc",), "3"), (("",), "0"), (("a b",), "3"), (("!",), "1")],
  """
  int length = 0;

  while (text[length])
      length++;
  return length;
  """)

VETOR = """
    int values[32];
    int n = argc - 1;
    for (int i = 0; i < n; i++)
        values[i] = atoi(argv[i + 1]);
    @(values, n);
    for (int i = 0; i < n; i++)
        printf(i ? " %d" : "%d", values[i]);
"""

f("reverse_ints", "Inverter um vetor de inteiros", "medium", "vetores ponteiros-2 whiles",
  "Inverta a ordem dos n inteiros no próprio vetor. Para n igual a zero ou um, preserve o vetor.",
  "Reverse the n integers in place. With n zero or one, leave the array alone.",
  "void @(int *values, int n)", VETOR,
  [(("1", "2", "3"), "3 2 1"), (("4", "-1", "0", "8"), "8 0 -1 4"), (("7",), "7"), ((), "")],
  """
  int left = 0;

  while (left < n - 1)
  {
      int temp = values[left];

      values[left] = values[n - 1];
      values[n - 1] = temp;
      left++;
      n--;
  }
  """)

f("sort_ints_down", "Ordenar inteiros em ordem decrescente", "medium", "vetores ordenacao",
  "Ordene os n inteiros do maior para o menor, no próprio vetor. Preserve as repetições. O vetor pode estar vazio.",
  "Sort the n integers from largest to smallest in place. Keep duplicates. The array may be empty.",
  "void @(int *values, int n)", VETOR,
  [(("3", "-1", "3", "9"), "9 3 3 -1"), (("-2", "1"), "1 -2"), ((), ""), (("4",), "4")],
  """
  int i = 1;

  while (i < n)
  {
      int value = values[i];
      int j = i;

      while (j > 0 && values[j - 1] < value)
      {
          values[j] = values[j - 1];
          j--;
      }
      values[j] = value;
      i++;
  }
  """)


v = lista.variacao
v("set_to_ten", "set_to_zero", "Zerar um inteiro por ponteiro",
  "Escreva zero no inteiro apontado por value.", "Store zero in the int pointed to by value.",
  [(("3",), "0"), (("-14",), "0"), (("0",), "0")], mudancas=(("= 10", "= 0"),))

f("set_through_three", "Guardar um valor por três ponteiros", "easy", "ponteiros-2",
  "Escreva o valor recebido em n no inteiro alcançado por três ponteiros a partir de value.",
  "Write n to the int reached by dereferencing value three times.",
  "void @(int ***value, int n)",
  'int x = atoi(argv[1]); int *p = &x; int **pp = &p; @(&pp, atoi(argv[2])); printf("%d", x);',
  [(("7", "12"), "12"), (("9", "-4"), "-4"), (("-2", "0"), "0")], "***value = n;")

f("exchange_chars", "Trocar dois caracteres por ponteiro", "easy", "variaveis ponteiros-2 caracteres",
  "Troque os caracteres nos endereços first e second. Se os endereços forem iguais, o caractere fica como estava.",
  "Swap the characters at first and second. If both addresses are the same, the character stays unchanged.",
  "void @(char *first, char *second)",
  'char a = argv[1][0], b = argv[2][0]; @(&a, argc == 4 ? &a : &b); printf("%c%c", a, b);',
  [(("A", "B"), "BA"), (("?", " "), " ?"), (("X", "Z", "same"), "XZ")],
  "char temp = *first;\n\n*first = *second;\n*second = temp;")

f("split_seconds", "Separar minutos e segundos", "easy", "variaveis ponteiros-2",
  "Receba um total de segundos não negativo. Grave a quantidade de minutos inteiros em minutes e os segundos restantes em seconds.",
  "Take a nonnegative number of seconds. Store whole minutes in minutes and leftover seconds in seconds.",
  "void @(int total, int *minutes, int *seconds)",
  'int m, s; @(atoi(argv[1]), &m, &s); printf("%d %d", m, s);',
  [(("72",), "1 12"), (("2",), "0 2"), (("120",), "2 0"), (("0",), "0 0")], "*minutes = total / 60;\n*seconds = total % 60;")

v("divide_in_place", "store_remainder_first", "Guardar resto e quociente pelos ponteiros",
  "Leia o dividendo em a e o divisor em b. Grave o resto em a e o quociente em b. Os endereços são distintos, o dividendo é não negativo e o divisor é positivo.",
  "Read the dividend from a and divisor from b. Store remainder in a and quotient in b. Addresses are distinct, the dividend is nonnegative, and the divisor is positive.",
  [(("17", "5"), "2 3"), (("2", "7"), "2 0"), (("0", "2"), "0 0"), (("9", "3"), "0 3")],
  mudancas=(("*a /= *b;\n    *b = remainder;", "*b = *a / *b;\n    *a = remainder;"),))

f("show_text_in_brackets", "Exibir texto entre colchetes", "easy", "write whiles strings",
  "Escreva um colchete de abertura, o texto recebido e um de fechamento, nessa ordem. Para o texto vazio, escreva [].",
  "Write an opening bracket, the given text, then a closing bracket. For an empty string, write [].",
  "void @(const char *text)", "@(argv[1]);",
  [(("sol",), "[sol]"), (("",), "[]"), (("a b",), "[a b]")],
  """
  write(1, "[", 1);
  while (*text)
  {
      write(1, text, 1);
      text++;
  }
  write(1, "]", 1);
  """, permitidas=("write",), includes="<unistd.h>")

v("text_length", "first_word_length", "Medir o texto até o primeiro espaço",
  "Conte os caracteres antes do primeiro espaço ou do fim da cadeia. Retorne zero se ela começar com espaço ou estiver vazia.",
  "Count characters before the first space or the end of the string. Return zero if it starts with a space or is empty.",
  [(("lua cheia",), "3"), ((" olho",), "0"), (("sol",), "3"), (("",), "0")],
  mudancas=(("while (text[length])", "while (text[length] && text[length] != ' ')"),))

v("reverse_ints", "reverse_until_zero", "Inverter os inteiros antes do zero",
  "No próprio vetor, inverta apenas os elementos anteriores ao primeiro zero. Se o vetor não contiver zero, inverta todos os n elementos.",
  "Reverse only the integers before the first zero in place. If there is no zero, reverse all n elements.",
  [(("3", "2", "1", "0", "9"), "1 2 3 0 9"), (("0", "2"), "0 2"), (("1", "2"), "2 1"), ((), "")],
  mudancas=(("int left = 0;\n", "int left = 0;\n    int prefix = 0;\n\n    while (prefix < n && values[prefix] != 0)\n        prefix++;\n    n = prefix;\n"),))

v("sort_ints_down", "sort_readings_up", "Ordenar leituras da menor para a maior",
  "Ordene as n leituras em ordem crescente no próprio vetor. Preserve valores repetidos e aceite um vetor vazio.",
  "Sort n readings in ascending order in place. Keep duplicate values and accept an empty array.",
  [(("3", "-1", "3", "9"), "-1 3 3 9"), (("-2", "1"), "-2 1"), ((), ""), (("4",), "4")],
  mudancas=(("values[j - 1] < value", "values[j - 1] > value"),))
