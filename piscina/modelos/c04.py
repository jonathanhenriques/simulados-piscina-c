from .base import Lista

lista = Lista("C04")
f = lista.funcao
saida = {"permitidas": ("write",), "includes": "<unistd.h>"}

f("count_text_bytes", "Contar bytes de uma cadeia", "easy", "whiles strings classicas",
  "Retorne o comprimento do texto até o primeiro terminador.",
  "Return the length of the text up to its first terminator.",
  "unsigned int @(const char *text)", 'printf("%u", @(argv[1]));',
  [(("lua",), "3"), (("",), "0"), (("lua cheia",), "9"), (("?",), "1")],
  """
  unsigned int len = 0;

  while (text[len])
      len++;
  return len;
  """)

f("write_text", "Escrever uma cadeia na saída padrão", "easy", "whiles write strings classicas",
  "Exiba os caracteres do texto na ordem em que aparecem, até o terminador. Termine no último caractere.",
  "Write the characters in order up to the terminator. Stop at the last character.",
  "void @(const char *text)", "@(argv[1]);",
  [(("lua",), "lua"), (("",), ""), (("um dois",), "um dois"), (("a\nb",), "a\nb")],
  """
  while (*text)
  {
      write(1, text, 1);
      text++;
  }
  """, **saida)

f("write_count", "Escrever um contador em decimal", "medium", "write para-caracteres whiles classicas",
  "Exiba o contador não negativo n em decimal. Para zero, exiba 0. Termine no último dígito.",
  "Print the unsigned counter n in decimal. For zero print 0. Stop at the final digit.",
  "void @(unsigned int n)", "@((unsigned int)strtoul(argv[1], NULL, 10));",
  [(("42",), "42"), (("0",), "0"), (("8005",), "8005"), (("4294967295",), "4294967295")],
  """
  unsigned int divisor = 1;
  char digit;

  while (n / divisor >= 10)
      divisor *= 10;
  while (divisor > 0)
  {
      digit = '0' + (n / divisor) % 10;
      write(1, &digit, 1);
      divisor /= 10;
  }
  """, **saida)

f("read_signed_decimal", "Ler um número decimal com sinal", "medium", "para-numeros whiles classicas",
  "Ignore espaços ASCII iniciais. Leia um sinal opcional + ou -, seguido de dígitos decimais. Pare no primeiro caractere que não for dígito. Sem dígitos, retorne 0. O valor cabe em int.",
  "Skip leading ASCII spaces. Read an optional + or - followed by decimal digits. Stop at the first nondigit. If no digits, return 0. The value fits in an int.",
  "int @(const char *s)", 'printf("%d", @(argv[1]));',
  [(("  -42kg",), "-42"), (("+17",), "17"), (("--2",), "0"), (("",), "0"), (("-2147483648",), "-2147483648")],
  """
  long long value = 0;
  int sign = 1;

  while (*s == ' ')
      s++;
  if (*s == '-' || *s == '+')
  {
      if (*s == '-')
          sign = -1;
      s++;
  }
  while (*s >= '0' && *s <= '9')
      value = value * 10 + (*s++ - '0');
  return (int)(sign * value);
  """)

BASE_VALIDATION = """
static unsigned int base_size(const char *alphabet)
{
    unsigned int n = 0;

    while (alphabet[n])
    {
        unsigned int i = 0;

        if (alphabet[n] <= ' ' || alphabet[n] == 127 || alphabet[n] == '+' || alphabet[n] == '-')
            return 0;
        while (i < n)
        {
            if (alphabet[i] == alphabet[n])
                return 0;
            i++;
        }
        n++;
    }
    if (n < 2)
        return 0;
    return n;
}
"""

f("write_with_alphabet", "Escrever um número usando um alfabeto de dígitos", "hard", "write para-caracteres whiles classicas",
  "Exiba n usando os caracteres de alphabet como dígitos. O primeiro vale zero e a quantidade define a base. Um alfabeto com menos de dois caracteres, repetições, sinais ou espaços e controles ASCII é inválido. Nesse caso, a saída fica vazia.",
  "Write n using alphabet as the digit characters. Its first digit represents zero and its length is the base. Alphabets with fewer than two characters, duplicates, signs, spaces, or ASCII controls are invalid and yield no output.",
  "void @(unsigned int n, const char *alphabet)", "@((unsigned int)strtoul(argv[1], NULL, 10), argv[2]);",
  [(("13", "01"), "1101"), (("42", "0123456789abcdef"), "2a"), (("0", "ab"), "a"),
   (("5", "aba"), ""), (("3", "a+"), ""), (("3", "x"), ""), (("3", "x "), "")],
  """
  unsigned int size = base_size(alphabet);

  if (size)
      emit_number(n, alphabet, size);
  """, auxiliares=BASE_VALIDATION + """
  static void emit_number(unsigned int n, const char *alphabet, unsigned int size)
  {
      unsigned int divisor = 1;
      unsigned int digit;

      while (n / divisor >= size)
          divisor *= size;
      while (divisor > 0)
      {
          digit = (n / divisor) % size;
          write(1, &alphabet[digit], 1);
          divisor /= size;
      }
  }
  """, **saida)

f("read_with_alphabet", "Ler um número usando um alfabeto de dígitos", "hard", "para-numeros caracteres classicas",
  "Leia s usando alphabet como dígitos, começando em zero. Ignore espaços iniciais, aceite um sinal opcional e pare no primeiro caractere fora do alfabeto. Retorne zero se não houver dígitos ou se o alfabeto tiver menos de dois caracteres, repetições, sinais, espaços ou controles ASCII. O valor cabe em int.",
  "Read s using alphabet as digits starting at zero. Skip leading spaces, accept one optional sign, and stop at the first character outside the alphabet. Return zero for no digits or an invalid alphabet: fewer than two characters, duplicates, signs, spaces, or ASCII controls. The result fits int.",
  "int @(const char *s, const char *alphabet)", 'printf("%d", @(argv[1], argv[2]));',
  [(("  -101x", "01"), "-5"), (("+cba", "abc"), "21"), (("2a!", "0123456789abcdef"), "42"),
   (("1", "010"), "0"), (("1", ""), "0"), (("X", "01"), "0")],
  """
  unsigned int size = base_size(alphabet);
  long long value = 0;
  int sign = 1;

  if (!size)
      return 0;
  while (*s == ' ')
      s++;
  if (*s == '-' || *s == '+')
  {
      if (*s == '-')
          sign = -1;
      s++;
  }
  while (*s)
  {
      unsigned int digit = 0;

      while (digit < size && alphabet[digit] != *s)
          digit++;
      if (digit == size)
          break;
      value = value * size + digit;
      s++;
  }
  return (int)(value * sign);
  """, auxiliares=BASE_VALIDATION)


v = lista.variacao
v("count_text_bytes", "count_visible_nonspace", "Contar caracteres diferentes de espaço",
  "Retorne quantos caracteres do texto são diferentes do espaço ASCII. O texto pode estar vazio.",
  "Return the number of characters other than ASCII space. The string may be empty.",
  [(("c a",), "2"), (("",), "0"), (("  ",), "0"), (("a\tb",), "3")],
  mudancas=(("unsigned int len = 0;", "unsigned int len = 0;\n    unsigned int count = 0;"),
           ("while (text[len])\n        len++;\n    return len;",
            "while (text[len])\n    {\n        if (text[len] != ' ')\n            count++;\n        len++;\n    }\n    return count;")))

v("write_text", "write_until_newline", "Escrever somente a primeira linha",
  "Escreva os caracteres do texto até a primeira quebra de linha ou até o fim da cadeia. Escreva somente os caracteres anteriores à quebra.",
  "Write the text up to its first newline or the end of the string. Write only the characters before the newline.",
  [(("lua\nsol",), "lua"), (("\nabc",), ""), (("a b",), "a b"), (("",), "")],
  mudancas=(("while (*text)", r"while (*text && *text != '\n')"),))

f("write_fixed_counter", "Escrever um contador com três dígitos", "medium", "write para-caracteres",
  "Exiba n com exatamente três dígitos decimais. Complete à esquerda com zeros. A entrada vai de 0 a 999.",
  "Print n using exactly three decimal digits, padding on the left with zeros. Input ranges from 0 to 999.",
  "void @(unsigned int n)", "@((unsigned int)atoi(argv[1]));",
  [(("7",), "007"), (("42",), "042"), (("0",), "000"), (("999",), "999")],
  """
  char digits[3];

  digits[0] = '0' + n / 100;
  digits[1] = '0' + n / 10 % 10;
  digits[2] = '0' + n % 10;
  write(1, digits, 3);
  """, **saida)

v("read_signed_decimal", "read_decimal_after_tabs", "Ler um inteiro após espaços e tabulações",
  "Ignore os espaços e tabulações no início. Leia um sinal opcional e os dígitos decimais seguintes. Pare no primeiro caractere que não for dígito. Sem dígitos, retorne 0. O resultado cabe em int.",
  "Skip leading spaces and tabs, then read an optional sign followed by decimal digits. Stop at the first nondigit. If no digits follow, return 0. The result fits int.",
  [(("\t -17A",), "-17"), ((" +10",), "10"), (("\t",), "0"), (("--7",), "0"), (("-2147483648",), "-2147483648")],
  mudancas=(("while (*s == ' ')", r"while (*s == ' ' || *s == '\t')"),))

f("write_octal", "Exibir um inteiro em octal", "medium", "write para-caracteres whiles",
  "Exiba n na base oito. Para zero, exiba 0. Termine no último dígito.",
  "Print n in base eight. For zero print 0. Stop at the final digit.",
  "void @(unsigned int n)", "@((unsigned int)strtoul(argv[1], NULL, 10));",
  [(("15",), "17"), (("0",), "0"), (("8",), "10"), (("4294967295",), "37777777777")],
  """
  unsigned int divisor = 1;
  char digit;

  while (n / divisor >= 8)
      divisor *= 8;
  while (divisor > 0)
  {
      digit = '0' + (n / divisor) % 8;
      write(1, &digit, 1);
      divisor /= 8;
  }
  """, **saida)

f("read_octal_digits", "Converter octal para número", "medium", "para-numeros caracteres classicas",
  "Leia os dígitos iniciais no intervalo de 0 a 7. Retorne o valor em base oito. Pare no primeiro byte fora do intervalo. Sem dígitos, retorne zero. O resultado cabe em unsigned int.",
  "Read the leading digits from 0 through 7 and return their base-eight value. Stop at the first byte outside that range. With no digits, return zero. The result fits unsigned int.",
  "unsigned int @(const char *s)", 'printf("%u", @(argv[1]));',
  [(("17",), "15"), (("42x",), "34"), (("8",), "0"), (("",), "0"), (("37777777777",), "4294967295")],
  """
  unsigned int value = 0;

  while (*s >= '0' && *s <= '7')
      value = value * 8 + (*s++ - '0');
  return value;
  """)
