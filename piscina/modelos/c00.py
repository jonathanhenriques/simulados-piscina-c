from itertools import combinations

from .base import Lista

lista = Lista("C00")
f = lista.funcao
saida = {"permitidas": ("write",), "includes": "<unistd.h>"}
basico = "variaveis write caracteres"

f("show_char", "Mostrar um caractere", "easy", basico,
  "Exiba na saída padrão o caractere recebido em c. A saída tem um único byte.",
  "Write character c to standard output. The output has one byte.",
  "void @(char c)", "@(argv[1][0]);",
  [(("Q",), "Q"), (("7",), "7"), (("?",), "?"), ((" ",), " ")],
  "write(1, &c, 1);", **saida)

for nome, titulo, inicio, fim, passo in (
    ("show_alphabet", "Mostrar o alfabeto em maiúsculas", "A", "Z", 1),
    ("show_reverse_alphabet", "Mostrar o alfabeto em ordem inversa", "Z", "A", -1),
    ("show_digits_down", "Mostrar os dígitos em ordem decrescente", "9", "0", -1),
):
    texto = "".join(map(chr, range(ord(inicio), ord(fim) + passo, passo)))
    teste, mudanca = ("<=", "++") if passo > 0 else (">=", "--")
    f(nome, titulo, "easy", "variaveis whiles write caracteres",
      f"Exiba os caracteres de '{inicio}' até '{fim}', incluindo as duas pontas. Use um while. Escreva os caracteres juntos em uma linha, sem quebra no fim.",
      f"Write the characters from '{inicio}' through '{fim}', inclusive. Use a while loop. Write the characters together without a trailing newline.",
      "void @(void)", "@();", [((), texto)],
      f"""
      char c = '{inicio}';

      while (c {teste} '{fim}')
      {{
          write(1, &c, 1);
          c{mudanca};
      }}
      """, **saida)

f("show_zero_sign", "Mostrar o sinal de um inteiro", "easy", "variaveis condicoes write",
  "Mostre '-' para um valor negativo, '+' para um positivo e '0' para zero. Escreva apenas esse caractere.",
  "Print '-' for negative, '+' for positive, or '0' for zero. Write only that character.",
  "void @(int n)", "@(atoi(argv[1]));",
  [(("-12",), "-"), (("9",), "+"), (("0",), "0"), (("2147483647",), "+")],
  """
  char c = '0';

  if (n < 0)
      c = '-';
  if (n > 0)
      c = '+';
  write(1, &c, 1);
  """, **saida)

f("show_increasing_triplets", "Mostrar trios crescentes", "medium", "whiles write caracteres",
  "Mostre todos os trios crescentes de dígitos de 1 a 5, começando por 123. Separe os trios por vírgula e espaço. Termine no último trio.",
  "Print all strictly increasing triples of digits from 1 through 5, starting with 123. Separate triples with a comma and a space. Stop at the last triple.",
  "void @(void)", "@();",
  [((), ", ".join(map("".join, combinations("12345", 3))))],
  """
  char trio[3] = {'1', '2', '3'};

  while (trio[0] <= '3')
  {
      trio[1] = trio[0] + 1;
      while (trio[1] <= '4')
      {
          trio[2] = trio[1] + 1;
          while (trio[2] <= '5')
          {
              if (trio[0] != '1' || trio[1] != '2' || trio[2] != '3')
                  write(1, ", ", 2);
              write(1, trio, 3);
              trio[2]++;
          }
          trio[1]++;
      }
      trio[0]++;
  }
  """, **saida)

f("show_ticket_pairs", "Mostrar pares de fichas", "medium", "whiles write para-caracteres",
  "Receba um limite de 1 a 30. Exiba os pares a-b com 0 ≤ a < b ≤ limite em ordem crescente. Mostre cada número com dois dígitos e separe os pares por vírgula e espaço.",
  "Take a limit from 1 to 30. Write pairs a-b with 0 <= a < b <= limit in increasing order. Use two digits for each number and comma-space between pairs.",
  "void @(int limit)", "@(atoi(argv[1]));",
  [((str(n),), ", ".join(f"{a:02}-{b:02}" for a, b in combinations(range(n + 1), 2))) for n in (2, 1, 4, 11)],
  """
  char pair[5];
  int a = 0;

  pair[2] = '-';
  while (a < limit)
  {
      int b = a + 1;

      while (b <= limit)
      {
          if (a != 0 || b != 1)
              write(1, ", ", 2);
          pair[0] = '0' + a / 10;
          pair[1] = '0' + a % 10;
          pair[3] = '0' + b / 10;
          pair[4] = '0' + b % 10;
          write(1, pair, 5);
          b++;
      }
      a++;
  }
  """, **saida)

f("show_decimal_value", "Mostrar um inteiro em decimal", "medium", "write para-caracteres whiles classicas",
  "Escreva o inteiro n em decimal, com o sinal '-' para valores negativos. Inclua zero e todos os valores de int de 32 bits. Termine no último dígito.",
  "Write n in decimal with a minus sign for negative values. Support zero and all 32-bit int values. Stop at the last digit.",
  "void @(int n)", "@(atoi(argv[1]));",
  [((str(n),), str(n)) for n in (42, -12, 0, -2147483648, 2147483647)],
  """
  long long magnitude = n;

  if (n < 0)
  {
      write(1, "-", 1);
      magnitude = -magnitude;
  }
  show_unsigned(magnitude);
  """, auxiliares="""
  static void show_unsigned(long long n)
  {
      long long divisor = 1;
      char digit;

      while (n / divisor >= 10)
          divisor *= 10;
      while (divisor > 0)
      {
          digit = '0' + (n / divisor) % 10;
          write(1, &digit, 1);
          divisor /= 10;
      }
  }
  """, **saida)

f("show_digit_groups", "Mostrar combinações de tamanho n", "hard", "write whiles caracteres",
  "Receba n entre 1 e 6. Mostre todos os grupos crescentes de n dígitos distintos escolhidos de 0 a 5. Exiba os grupos em ordem e use ' | ' entre eles, sem separador no fim.",
  "Take n from 1 through 6. Print all groups of n distinct increasing digits taken from 0 through 5. Print groups in order with ' | ' between them.",
  "void @(int n)", "@(atoi(argv[1]));",
  [((str(n),), " | ".join(map("".join, combinations("012345", n)))) for n in (2, 1, 3, 6)],
  """
  char digits[6];
  int i = 0;

  while (i < n)
  {
      digits[i] = '0' + i;
      i++;
  }
  write(1, digits, n);
  while (next_group(digits, n))
  {
      write(1, " | ", 3);
      write(1, digits, n);
  }
  """, auxiliares="""
  static int next_group(char *digits, int n)
  {
      int i = n - 1;

      while (i >= 0 && digits[i] == '5' - (n - 1 - i))
          i--;
      if (i < 0)
          return 0;
      digits[i]++;
      i++;
      while (i < n)
      {
          digits[i] = digits[i - 1] + 1;
          i++;
      }
      return 1;
  }
  """, **saida)

f("print_pair", "Exibir dois caracteres", "easy", basico,
  "Exiba os dois caracteres recebidos. Mostre first e depois second, juntos.",
  "Write the two characters, first followed by second.",
  "void @(char first, char second)", "@(argv[1][0], argv[2][0]);",
  [(("O", "K"), "OK"), (("?", "!"), "?!"), (("a", "a"), "aa"), ((" ", "Z"), " Z")],
  "write(1, &first, 1);\nwrite(1, &second, 1);", **saida)

for nome, titulo, pt, en, param, inicio, teste, passo, exemplos in (
    ("print_letters_up", "Exibir letras até a letra recebida",
     "Exiba as letras de 'A' até last", "Write the letters from 'A' through last",
     "last", "'A'", "<= last", "++", [("E", "ABCDE"), ("C", "ABC"), ("A", "A"), ("Z", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")]),
    ("print_letters_down", "Exibir letras da letra recebida até A",
     "Exiba as letras de first até 'A'", "Write the letters from first down through 'A'",
     "first", "first", ">= 'A'", "--", [("E", "EDCBA"), ("C", "CBA"), ("A", "A"), ("Z", "ZYXWVUTSRQPONMLKJIHGFEDCBA")]),
):
    f(nome, titulo, "easy", "variaveis whiles write caracteres",
      pt + ", incluindo as duas pontas. Use um while. O parâmetro é uma letra maiúscula de A a Z. Escreva apenas as letras.",
      en + ", inclusive. Use a while loop. The parameter is an uppercase letter from A to Z. Write only the letters.",
      f"void @(char {param})", "@(argv[1][0]);", [((c,), s) for c, s in exemplos],
      f"""
      char c = {inicio};

      while (c {teste})
      {{
          write(1, &c, 1);
          c{passo};
      }}
      """, **saida)


v = lista.variacao
v("show_digits_down", "show_even_digits", "Exibir os dígitos pares",
  "Mostre os dígitos pares de 0 a 8 em ordem crescente. Use um while. Escreva somente os dígitos.",
  "Print the even digits from 0 to 8 in increasing order using a while loop. Write only the digits.",
  [((), "02468")], mudancas=(("'9'", "'0'"), ("c >= '0'", "c <= '8'"), ("c--;", "c += 2;")),
  assuntos="variaveis whiles write caracteres")

v("show_zero_sign", "show_temperature_tag", "Exibir a faixa de temperatura",
  "Receba uma temperatura inteira. Escreva F abaixo de 15, A acima de 25 e M de 15 a 25, incluindo os limites. Escreva apenas a letra.",
  "Given an integer temperature, write F below 15, A above 25 and M from 15 through 25. Write only the letter.",
  [(("14",), "F"), (("15",), "M"), (("25",), "M"), (("26",), "A"), (("-20",), "F")],
  mudancas=(("'0'", "'M'"), ("n < 0", "n < 15"), ("'-'", "'F'"), ("n > 0", "n > 25"), ("'+'", "'A'")))

v("show_increasing_triplets", "show_decreasing_triplets", "Exibir trios decrescentes",
  "Mostre os trios estritamente decrescentes de dígitos de 1 a 5. Comece pelo trio 543 e siga em ordem decrescente. Use um espaço entre trios.",
  "Write all strictly decreasing triples made from digits 1 through 5. Start with 543 and continue in descending order. Separate triples with one space.",
  [((), " ".join(map("".join, combinations("54321", 3))))],
  mudancas=(("{'1', '2', '3'}", "{'5', '4', '3'}"), ("trio[0] <= '3'", "trio[0] >= '3'"),
           ("trio[0] + 1", "trio[0] - 1"), ("trio[1] <= '4'", "trio[1] >= '2'"),
           ("trio[1] + 1", "trio[1] - 1"), ("trio[2] <= '5'", "trio[2] >= '1'"),
           ("trio[0] != '1' || trio[1] != '2'", "trio[0] != '5' || trio[1] != '4'"),
           ('write(1, ", ", 2)', 'write(1, " ", 1)'),
           ("trio[0]++", "trio[0]--"), ("trio[1]++", "trio[1]--"), ("trio[2]++", "trio[2]--")))

v("show_ticket_pairs", "show_gap_pairs", "Exibir pares separados por pelo menos dois",
  "Receba um limite de 2 a 30. Exiba em ordem os pares a-b com 0 ≤ a < b ≤ limite e diferença de pelo menos dois. Mostre cada número com dois dígitos e separe os pares com vírgula e espaço.",
  "Take a limit from 2 through 30. Write pairs a-b with 0 <= a < b <= limit and a gap of at least two. Print two digits per number and comma-space between pairs.",
  [((str(n),), ", ".join(f"{a:02}-{b:02}" for a, b in combinations(range(n + 1), 2) if b - a >= 2)) for n in (3, 2, 10)],
  mudancas=(("int b = a + 1", "int b = a + 2"), ("b != 1", "b != 2")))

v("show_decimal_value", "show_bracketed_integer", "Exibir um inteiro entre colchetes",
  "Escreva n em decimal dentro de colchetes. Para um número negativo, inclua o sinal depois do colchete de abertura. A entrada pode ser qualquer int de 32 bits.",
  "Write n in decimal in square brackets. For a negative value put the sign after the opening bracket. Support every 32-bit int.",
  [((str(n),), f"[{n}]") for n in (0, 7, -14, -2147483648)],
  mudancas=(("    if (n < 0)", '    write(1, "[", 1);\n    if (n < 0)'),
           ("    show_unsigned(magnitude);", '    show_unsigned(magnitude);\n    write(1, "]", 1);')))

v("show_digit_groups", "show_letter_groups", "Exibir combinações de letras",
  "Receba n entre 1 e 6. Mostre todos os grupos crescentes de n letras distintas escolhidas de A a F. Use uma vírgula entre grupos.",
  "Take n from 1 through 6. Write all increasing groups of n distinct letters from A through F. Separate groups with a comma.",
  [((str(n),), ",".join(map("".join, combinations("ABCDEF", n)))) for n in (2, 6, 1, 4)],
  mudancas=(("'0'", "'A'"), ("'5'", "'F'"), ('" | ", 3', '",", 1')),
  assuntos="write whiles caracteres")
