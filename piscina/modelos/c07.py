from .base import Lista

lista = Lista("C07")
f = lista.funcao
alocar = {"includes": "<stdlib.h>", "permitidas": ("malloc",)}
memoria = "malloc ponteiros-2"

DRIVER_TEXTO = """
char original[128];
strcpy(original, argv[1]);
char *r = @(argv[1]);
if (!r || r == argv[1] || strcmp(original, argv[1]))
    return 1;
printf("%s", r);
free(r);
"""

f("duplicate_text", "Alocar uma cópia de um texto", "medium", memoria + " strings classicas",
  "Aloque uma nova cadeia com os mesmos caracteres de src e seu terminador, mesmo se o texto estiver vazio. Preserve src. Retorne NULL se a alocação falhar.",
  "Allocate a new string containing src and its terminator, including for an empty string. Preserve src. Return NULL on allocation failure.",
  "char *@(const char *src)", DRIVER_TEXTO,
  [(("rio",), "rio"), (("",), ""), (("uma frase",), "uma frase")],
  """
  unsigned int length = 0;
  unsigned int i = 0;
  char *copy;

  while (src[length])
      length++;
  copy = malloc(length + 1);
  if (!copy)
      return NULL;
  while (i <= length)
  {
      copy[i] = src[i];
      i++;
  }
  return copy;
  """, **alocar)

f("allocate_int_interval", "Alocar um intervalo de inteiros", "medium", memoria + " vetores",
  "Aloque e retorne um vetor com os valores de first até last, incluindo os dois limites. Se first for maior que last ou se malloc falhar, retorne NULL. Os limites estão entre -1000 e 1000.",
  "Allocate and return an array containing first through last, inclusive. Return NULL if first is greater than last or allocation fails. Bounds are between -1000 and 1000.",
  "int *@(int first, int last)",
  """
  int first = atoi(argv[1]), last = atoi(argv[2]);
  int *values = @(first, last);
  if (!values)
      printf("NULL");
  else {
      for (int i = 0; i <= last - first; i++)
          printf(i ? " %d" : "%d", values[i]);
      free(values);
  }
  """,
  [(("2", "4"), "2 3 4"), (("5", "3"), "NULL"), (("-2", "1"), "-2 -1 0 1"), (("7", "7"), "7")],
  """
  int *values;
  int i = 0;

  if (first > last)
      return NULL;
  values = malloc((last - first + 1) * sizeof(*values));
  if (!values)
      return NULL;
  while (i <= last - first)
  {
      values[i] = first + i;
      i++;
  }
  return values;
  """, **alocar)

f("allocate_range_out", "Entregar um vetor e seu tamanho", "medium", memoria + " vetores",
  "Aloque um vetor com os inteiros de first até antes de end. Grave o endereço em out e retorne a quantidade. Se first for maior ou igual a end, grave NULL e retorne 0. Se a alocação falhar, grave NULL e retorne -1. Os limites estão entre -1000 e 1000.",
  "Allocate integers from first up to but excluding end. Store the pointer in out and return the count. For first >= end, store NULL and return 0. On allocation failure, store NULL and return -1. Bounds are between -1000 and 1000.",
  "int @(int first, int end, int **out)",
  """
  int sentinel;
  int *values = &sentinel;
  int n = @(atoi(argv[1]), atoi(argv[2]), &values);
  if (values == &sentinel || (n > 0 && !values) || (n == 0 && values))
      return 1;
  printf("%d", n);
  for (int i = 0; i < n; i++)
      printf(" %d", values[i]);
  free(values);
  """,
  [(("2", "5"), "3 2 3 4"), (("5", "3"), "0"), (("2", "2"), "0"), (("-2", "1"), "3 -2 -1 0")],
  """
  int count = end - first;
  int i = 0;

  *out = NULL;
  if (count <= 0)
      return 0;
  *out = malloc(count * sizeof(**out));
  if (!*out)
      return -1;
  while (i < count)
  {
      (*out)[i] = first + i;
      i++;
  }
  return count;
  """, **alocar)

f("join_words_with_char", "Juntar palavras em uma nova cadeia", "hard", memoria + " strings vetores",
  "Aloque uma cadeia com os n textos na mesma ordem e o caractere sep entre vizinhos. Textos vazios também ocupam uma posição. Se n for zero, aloque uma cadeia vazia. Retorne NULL se malloc falhar.",
  "Allocate a string with the n strings in order and sep between neighbors. Empty strings still take up a position. For n zero allocate an empty string. Return NULL on allocation failure.",
  "char *@(const char **words, unsigned int n, char sep)",
  """
  const char *words[32];
  for (int i = 2; i < argc; i++)
      words[i - 2] = argv[i];
  char *r = @(words, (unsigned int)(argc - 2), argv[1][0]);
  if (!r) return 1;
  puts(r);
  free(r);
  """,
  [((",", "sol", "lua"), "sol,lua\n"), (("/", "a", "", "b"), "a//b\n"), (("-",), "\n"), (("-", "um"), "um\n")],
  """
  size_t length = 0;
  size_t next = 0;
  unsigned int i = 0;
  char *text;

  if (n)
      length = n - 1;
  while (i < n)
  {
      const char *word = words[i++];

      while (*word++)
          length++;
  }
  text = malloc(length + 1);
  if (!text)
      return NULL;
  i = 0;
  while (i < n)
  {
      const char *word = words[i];

      if (i)
          text[next++] = sep;
      while (*word)
          text[next++] = *word++;
      i++;
  }
  text[next] = '\\0';
  return text;
  """, **alocar)

f("convert_digit_alphabets", "Converter um texto entre dois alfabetos de dígitos", "hard", memoria + " para-numeros para-caracteres",
  "Converta text do alfabeto source para target. Em cada alfabeto, o primeiro caractere vale zero. Os alfabetos têm de 2 a 16 caracteres distintos, text é válido e o valor cabe em unsigned int. Retorne uma cadeia alocada, sem zeros extras, ou NULL se malloc falhar.",
  "Convert text from source digits to target digits. In each alphabet the first character represents zero. Alphabets have 2 to 16 distinct characters, text is valid and its value fits unsigned int. Return an allocated string without extra zeros, or NULL on allocation failure.",
  "char *@(const char *text, const char *source, const char *target)",
  """
  char *result = @(argv[1], argv[2], argv[3]);
  if (!result) return 1;
  printf("%s", result);
  free(result);
  """,
  [(("101010", "01", "0123456789abcdef"), "2a"), (("2a", "0123456789abcdef", "01"), "101010"),
   (("aaa", "ab", "XY"), "X"), (("0005", "0123456789", "ab"), "bab"),
   (("ffffffff", "0123456789abcdef", "01"), "1" * 32)],
  """
  unsigned int value = decode(text, source, alphabet_size(source));
  unsigned int base = alphabet_size(target);
  unsigned int rest = value;
  unsigned int length = 1;
  char *result;

  while (rest >= base)
  {
      rest /= base;
      length++;
  }
  result = malloc(length + 1);
  if (!result)
      return NULL;
  result[length] = '\\0';
  while (length)
  {
      result[--length] = target[value % base];
      value /= base;
  }
  return result;
  """, auxiliares="""
  static unsigned int alphabet_size(const char *digits)
  {
      unsigned int size = 0;

      while (digits[size])
          size++;
      return size;
  }

  static unsigned int decode(const char *s, const char *alphabet, unsigned int base)
  {
      unsigned int value = 0;

      while (*s)
      {
          unsigned int digit = 0;

          while (alphabet[digit] != *s)
              digit++;
          value = value * base + digit;
          s++;
      }
      return value;
  }
  """, **alocar)

f("split_by_separators", "Separar um texto usando vários separadores", "hard", memoria + " strings vetores classicas",
  "Separe text sempre que um caractere estiver na cadeia separators. Uma cadeia vazia de separadores mantém o texto inteiro como uma parte se ele não estiver vazio. Pule partes vazias. Aloque cada parte e o vetor de ponteiros, terminado por NULL. Para uma entrada sem partes, o vetor tem apenas NULL. Se uma alocação falhar, libere as anteriores e retorne NULL.",
  "Split text on characters in separators, skipping empty parts. With empty separators, keep the whole string as one part if it is nonempty. Allocate each part and a NULL-terminated pointer array. For no parts, the array contains only NULL. On allocation failure, free previous allocations and return NULL.",
  "char **@(const char *text, const char *separators)",
  """
  char **parts = @(argv[1], argv[2]);
  if (!parts) return 1;
  for (int i = 0; parts[i]; i++) {
      printf("[%s]", parts[i]);
      free(parts[i]);
  }
  free(parts);
  """,
  [(("a;;bc;", ";"), "[a][bc]"), ((";;;",";"), ""), (("", ","), ""), (("lua cheia", ","), "[lua cheia]"), ((",,a,b", ","), "[a][b]"), (("a,b;c", ",;"), "[a][b][c]"), (("a b,c", ""), "[a b,c]")],
  """
  const char *cursor = text;
  size_t count = 0;
  size_t i = 0;
  char **parts;

  while (*cursor)
  {
      if (word_length(&cursor, separators))
          count++;
  }
  parts = malloc((count + 1) * sizeof(*parts));
  if (!parts)
      return NULL;
  while (i < count)
  {
      size_t n = word_length(&text, separators);
      const char *start = text - n;
      size_t j = 0;

      parts[i] = malloc(n + 1);
      if (!parts[i])
      {
          while (i)
              free(parts[--i]);
          free(parts);
          return NULL;
      }
      while (j < n)
      {
          parts[i][j] = start[j];
          j++;
      }
      parts[i++][n] = '\\0';
  }
  parts[i] = NULL;
  return parts;
  """, includes="<stdlib.h>", permitidas=("malloc", "free"), auxiliares="""
  static int is_separator(char c, const char *separators)
  {
      while (*separators)
      {
          if (c == *separators++)
              return 1;
      }
      return 0;
  }

  static size_t word_length(const char **cursor, const char *separators)
  {
      const char *start;

      while (**cursor && is_separator(**cursor, separators))
          (*cursor)++;
      start = *cursor;
      while (**cursor && !is_separator(**cursor, separators))
          (*cursor)++;
      return (size_t)(*cursor - start);
  }
  """)


v = lista.variacao
v("duplicate_text", "duplicate_lowercase_text", "Alocar uma cópia em minúsculas",
  "Aloque uma cópia de src, incluindo o terminador, e converta suas letras maiúsculas em minúsculas. Preserve src e os demais caracteres. Retorne NULL se malloc falhar.",
  "Allocate a null-terminated copy of src and lowercase its uppercase letters. Preserve src and all other characters. Return NULL on allocation failure.",
  [(("Lua 123",), "lua 123"), (("",), ""), (("ABC!",), "abc!"), (("rio",), "rio")],
  mudancas=(("copy[i] = src[i];", "copy[i] = src[i];\n        if (copy[i] >= 'A' && copy[i] <= 'Z')\n            copy[i] = copy[i] - 'A' + 'a';"),),
  assuntos=memoria + " strings caracteres classicas")

v("allocate_int_interval", "allocate_reverse_interval", "Alocar um intervalo em ordem decrescente",
  "Aloque os inteiros de last até first em ordem decrescente, incluindo os dois limites. Retorne NULL se first for maior que last ou se malloc falhar. Os limites estão entre -1000 e 1000.",
  "Allocate the integers from last down to first, inclusive. Return NULL if first is greater than last or allocation fails. Bounds range from -1000 to 1000.",
  [(("2", "4"), "4 3 2"), (("5", "3"), "NULL"), (("-2", "1"), "1 0 -1 -2"), (("7", "7"), "7")],
  mudancas=(("first + i", "last - i"),))

v("allocate_range_out", "allocate_steps_out", "Alocar inteiros de dois em dois",
  "Aloque os valores first, first + 2 e assim por diante, enquanto forem menores que end. Grave o endereço em out e retorne a quantidade. Para intervalo vazio, grave NULL e retorne 0. Se malloc falhar, grave NULL e retorne -1. Os limites estão entre -1000 e 1000.",
  "Allocate first, first + 2 and so on while below end. Write the address to out and return the count. For an empty range, store NULL and return 0. On allocation failure, store NULL and return -1. Bounds range from -1000 to 1000.",
  [(("2", "8"), "3 2 4 6"), (("5", "3"), "0"), (("7", "8"), "1 7"), (("-2", "1"), "2 -2 0")],
  mudancas=(("int count = end - first;", "int count = (end - first + 1) / 2;"), ("first + i;", "first + 2 * i;")))

v("join_words_with_char", "join_nonempty_words", "Juntar palavras pulando cadeias vazias",
  "Aloque uma cadeia com os textos não vazios de words na ordem original. Coloque sep somente entre textos incluídos. Se nenhum for incluído, aloque uma cadeia vazia. Retorne NULL em caso de falha.",
  "Allocate a string from the nonempty elements of words in order, with sep only between included items. Allocate an empty string if none qualify. Return NULL on failure.",
  [((",", "sol", "lua"), "sol,lua\n"), (("/", "", "a", "", "b", ""), "a/b\n"),
   (("-", "", ""), "\n"), (("-",), "\n"), (("-", "um", ""), "um\n")],
  mudancas=(("    if (n)\n        length = n - 1;\n", ""),
           ("        while (*word++)\n            length++;", "        if (*word && length)\n            length++;\n        while (*word++)\n            length++;"),
           ("        if (i)\n            text[next++] = sep;", "        if (*word && next)\n            text[next++] = sep;")))

f("decimal_to_binary_text", "Alocar a conversão de decimal para binário", "hard", memoria + " para-numeros para-caracteres",
  "Receba uma cadeia não vazia de dígitos decimais cujo valor cabe em unsigned int. Retorne uma nova cadeia com o mesmo valor em binário, sem prefixo nem zeros extras. Para zero, use a cadeia '0'. Retorne NULL se malloc falhar.",
  "Read a nonempty decimal digit string whose value fits unsigned int. Return a newly allocated binary string without a prefix or extra zeros. For zero, use the string '0'. Return NULL on allocation failure.",
  "char *@(const char *decimal)", DRIVER_TEXTO,
  [(("42",), "101010"), (("0",), "0"), (("000255",), "11111111"), (("4294967295",), "1" * 32)],
  """
  unsigned int value = 0;
  unsigned int length = 1;
  unsigned int copy;
  char *binary;

  while (*decimal)
      value = value * 10 + (*decimal++ - '0');
  copy = value;
  while (copy >= 2)
  {
      length++;
      copy /= 2;
  }
  binary = malloc(length + 1);
  if (!binary)
      return NULL;
  binary[length] = '\\0';
  while (length)
  {
      binary[--length] = '0' + value % 2;
      value /= 2;
  }
  return binary;
  """, **alocar)

v("split_by_separators", "split_words_and_spaces", "Separar texto também por espaços",
  "Separe text em espaços ou em qualquer caractere de separators. Pule partes vazias. Aloque as partes e um vetor terminado por NULL. Sem partes, retorne um vetor que contém apenas NULL. Se alguma alocação falhar, libere as anteriores e retorne NULL.",
  "Split text on spaces or any character in separators, skipping empty parts. Allocate the parts and a NULL-terminated array. With no parts return an array containing only NULL. Free previous allocations and return NULL on failure.",
  [(("a;;bc d", ";"), "[a][bc][d]"), ((";; ;", ";"), ""), (("", ","), ""),
   (("lua cheia", ""), "[lua][cheia]"), (("a b/c,d", "/,"), "[a][b][c][d]")],
  mudancas=(("static int is_separator(char c, const char *separators)\n{", "static int is_separator(char c, const char *separators)\n{\n    if (c == ' ')\n        return 1;"),))
