from .base import Lista

lista = Lista("C03")
f = lista.funcao
classicas = "strings whiles classicas"

for nome, titulo, nivel, assinatura, chamada, pt, en, limite, exemplos in (
    ("compare_texts", "Comparar dois textos", "easy", "int @(const char *a, const char *b)", "@(argv[1], argv[2])",
     "Compare os textos pela ordem dos bytes ASCII.", "Compare both strings in ASCII byte order.", "",
     [(("sol", "sol"), "0"), (("ab", "ac"), "-1"), (("bbb", "a"), "1"), (("a", "ab"), "-1")]),
    ("compare_text_prefix", "Comparar até n caracteres", "medium",
     "int @(const char *a, const char *b, unsigned int n)", "@(argv[1], argv[2], atoi(argv[3]))",
     "Compare até os n primeiros caracteres dos dois textos.", "Compare up to the first n characters.",
     "i < n && ", [(("sol", "sal", "1"), "0"), (("sol", "sal", "3"), "1"), (("a", "", "0"), "0"), (("a", "ab", "2"), "-1")]),
):
    condicao = "if (i == n)\n    return 0;\n" if limite else ""
    f(nome, titulo, nivel, classicas,
      pt + " Retorne -1 para menor, 0 para igual e 1 para maior.",
      en + " Return -1 for less, 0 for equal, or 1 for greater.",
      assinatura, f'printf("%d", {chamada});', exemplos,
      "unsigned int i = 0;\n\n"
      f"while ({limite}a[i] && a[i] == b[i])\n    i++;\n"
      f"{condicao}return ((unsigned char)a[i] > (unsigned char)b[i]) - ((unsigned char)a[i] < (unsigned char)b[i]);")

for nome, titulo, assinatura, chamada, pt, en, limite, exemplos in (
    ("append_text", "Anexar um texto ao outro", "char *@(char *dst, const char *src)", "@(dst, argv[2])",
     "Anexe todo src ao fim de dst.", "Append all of src to the end of dst.", "",
     [(("bom ", "dia"), "1|bom dia"), (("", "rio"), "1|rio"), (("sol", ""), "1|sol")]),
    ("append_text_prefix", "Anexar os primeiros n caracteres", "char *@(char *dst, const char *src, unsigned int n)",
     "@(dst, argv[2], atoi(argv[3]))", "Anexe até n caracteres de src ao fim de dst.",
     "Append at most n characters from src to the end of dst.", "i < n && ",
     [(("ab", "cdef", "2"), "1|abcd"), (("x", "yz", "8"), "1|xyz"), (("x", "y", "0"), "1|x"), (("", "", "2"), "1|")]),
):
    f(nome, titulo, "medium", classicas + " ponteiros-2",
      pt + " Termine o resultado com '\\0' e retorne o endereço original de dst. O destino tem espaço suficiente.",
      en + " Terminate the result with a null byte and return the original dst address. The destination has enough room.",
      assinatura, f'char dst[64]; strcpy(dst, argv[1]); char *r = {chamada}; printf("%d|%s", r == dst, dst);',
      exemplos,
      f"""
      char *end = dst;
      unsigned int i = 0;

      while (*end)
          end++;
      while ({limite}src[i])
      {{
          end[i] = src[i];
          i++;
      }}
      end[i] = '\\0';
      return dst;
      """)

f("find_text_piece", "Localizar o primeiro trecho no texto", "medium", classicas + " ponteiros-2",
  "Retorne um ponteiro para o início da primeira ocorrência de piece em text. Retorne text se piece estiver vazio. Retorne NULL se o trecho não aparecer.",
  "Return a pointer to the first occurrence of piece in text. For an empty piece, return text. If absent, return NULL.",
  "const char *@(const char *text, const char *piece)",
  'const char *r = @(argv[1], argv[2]); printf("%d", r ? (int)(r - argv[1]) : -1);',
  [(("banana", "ana"), "1"), (("banana", "na"), "2"), (("ab", ""), "0"), (("ab", "ba"), "-1"), (("", "x"), "-1")],
  """
  if (!*piece)
      return text;
  while (*text)
  {
      unsigned int i = 0;

      while (piece[i] && text[i] == piece[i])
          i++;
      if (!piece[i])
          return text;
      text++;
  }
  return 0;
  """)

f("append_to_capacity", "Anexar texto respeitando a capacidade", "hard", classicas + " ponteiros-2",
  "A capacidade inclui o terminador. Anexe a parte de src que cabe e preserve o terminador. Retorne o comprimento que os textos juntos teriam sem limite. Se não houver terminador no destino dentro da capacidade, preserve o destino e retorne capacity mais o comprimento de src.",
  "Capacity includes the terminator. Append what fits while preserving a terminator. Return the combined length without truncation. If dst has no terminator within capacity, leave it alone and return capacity plus the source length.",
  "unsigned int @(char *dst, const char *src, unsigned int capacity)",
  'char dst[64]; strcpy(dst, argv[1]); unsigned int n = @(dst, argv[2], atoi(argv[3])); printf("%u|%s", n, dst);',
  [(("ab", "cdef", "5"), "6|abcd"), (("ab", "cd", "12"), "4|abcd"), (("abc", "xyz", "2"), "5|abc"),
   (("ab", "cd", "0"), "2|ab"), (("", "", "1"), "0|")],
  """
  unsigned int used = 0;
  unsigned int i = 0;

  while (used < capacity && dst[used])
      used++;
  while (src[i])
  {
      if (used < capacity && i < capacity - used - 1)
          dst[used + i] = src[i];
      i++;
  }
  if (used < capacity && i < capacity - used)
      dst[used + i] = '\\0';
  else if (used < capacity)
      dst[capacity - 1] = '\\0';
  return used + i;
  """)


v = lista.variacao
f("compare_folded_text", "Comparar textos sem distinguir maiúsculas", "medium", classicas + " caracteres",
  "Compare a e b pela ordem ASCII, considerando as letras maiúsculas como minúsculas. Retorne -1, 0 ou 1. Preserve os textos.",
  "Compare a and b in ASCII order, treating uppercase letters as lowercase. Return -1, 0, or 1. Leave the input strings alone.",
  "int @(const char *a, const char *b)", 'printf("%d", @(argv[1], argv[2]));',
  [(("AB", "ab"), "0"), (("A", "b"), "-1"), (("bO", "B"), "1"), (("", ""), "0"), (("1", "A"), "-1")],
  """
  while (*a && lower(*a) == lower(*b))
  {
      a++;
      b++;
  }
  return (lower(*a) > lower(*b)) - (lower(*a) < lower(*b));
  """, auxiliares="""
  static unsigned char lower(unsigned char c)
  {
      if (c >= 'A' && c <= 'Z')
          return c - 'A' + 'a';
      return c;
  }
  """)

v("compare_text_prefix", "same_initial_bytes", "Verificar se os primeiros n caracteres coincidem",
  "Retorne 1 quando os textos forem iguais ao comparar até n bytes, ou 0 na primeira diferença. Para n igual a zero, retorne 1.",
  "Return 1 if the strings compare equal up to n bytes, or 0 at the first difference. For n zero, return 1.",
  [(("sol", "sal", "1"), "1"), (("sol", "sal", "3"), "0"), (("a", "", "0"), "1"), (("a", "ab", "2"), "0"), (("a", "a", "5"), "1")],
  mudancas=(("if (i == n)\n        return 0;", "if (i == n)\n        return 1;"),
           ("return ((unsigned char)a[i] > (unsigned char)b[i]) - ((unsigned char)a[i] < (unsigned char)b[i]);", "return a[i] == b[i];")))

v("append_text", "append_with_space", "Juntar dois textos com um espaço",
  "Anexe src ao fim de dst. Se ambos forem não vazios, escreva um espaço entre eles. Retorne dst. Há espaço suficiente no destino.",
  "Append src to dst. If both are nonempty, put one space between them. Return dst. There is enough room in the destination.",
  [(("bom", "dia"), "1|bom dia"), (("", "lua"), "1|lua"), (("sol", ""), "1|sol"), (("", ""), "1|")],
  mudancas=(("while (src[i])", "if (end != dst && *src)\n        *end++ = ' ';\n    while (src[i])"),))

v("append_text_prefix", "append_before_dash", "Anexar até um hífen ou até o limite",
  "Anexe a dst até n caracteres iniciais de src. Pare antes do primeiro hífen, se houver. Acrescente o terminador e retorne dst. O destino tem espaço suficiente.",
  "Append at most n initial characters of src to dst, stopping before the first hyphen. Add a terminator and return dst. The destination has enough room.",
  [(("ab", "cd-ef", "9"), "1|abcd"), (("x", "yz", "1"), "1|xy"), (("x", "-y", "3"), "1|x"), (("", "", "0"), "1|")],
  mudancas=(("i < n && src[i]", "i < n && src[i] && src[i] != '-'"),))

v("find_text_piece", "find_last_text_piece", "Localizar a última ocorrência de um trecho",
  "Retorne um ponteiro para a última ocorrência de piece em text, incluindo ocorrências que se sobrepõem. Retorne text se piece estiver vazio e NULL se não houver ocorrência.",
  "Return a pointer to the last occurrence of piece in text, including overlapping matches. Return text for an empty piece and NULL if absent.",
  [(("banana", "ana"), "3"), (("aaaa", "aa"), "2"), (("ab", ""), "0"), (("ab", "ba"), "-1"), (("", "x"), "-1")],
  mudancas=(("    if (!*piece)", "    const char *last = 0;\n\n    if (!*piece)"),
           ("if (!piece[i])\n            return text;", "if (!piece[i])\n            last = text;"),
           ("    return 0;", "    return last;")))

v("append_to_capacity", "append_record_with_limit", "Registrar um trecho dentro da capacidade",
  "Anexe src a dst até o limite de capacity, incluindo o terminador. Se dst já tiver um terminador dentro da capacidade, retorne o tamanho final gravado. Caso contrário, preserve dst e retorne capacity.",
  "Append src to dst within capacity, including the terminator. If dst is terminated within capacity, return the final stored length. Otherwise preserve dst and return capacity.",
  [(("ab", "cdef", "5"), "4|abcd"), (("ab", "cd", "12"), "4|abcd"), (("abc", "xyz", "2"), "2|abc"),
   (("ab", "cd", "0"), "0|ab"), (("", "", "1"), "0|")],
  mudancas=(("return used + i;", "if (used == capacity)\n        return capacity;\n    if (i >= capacity - used)\n        return capacity - 1;\n    return used + i;"),))
