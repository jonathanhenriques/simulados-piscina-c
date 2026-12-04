from .base import Lista

lista = Lista("C02")
f = lista.funcao
copia = "strings whiles ponteiros-2 classicas"
texto = "strings whiles caracteres condicoes"

f("copy_c_string", "Copiar um texto e seu terminador", "easy", copia,
  "Copie src para dst, incluindo o terminador. Retorne dst. A origem e o destino são separados e há espaço suficiente.",
  "Copy src into dst, including the terminator, and return dst. The buffers do not overlap and dst has enough room.",
  "char *@(char *dst, const char *src)",
  'char dst[64] = "?"; char *r = @(dst, argv[1]); printf("%d|%s", r == dst, dst);',
  [(("sol",), "1|sol"), (("",), "1|"), (("a b",), "1|a b")],
  """
  int i = 0;

  while (src[i])
  {
      dst[i] = src[i];
      i++;
  }
  dst[i] = '\\0';
  return dst;
  """)

f("copy_fixed_width", "Copiar para um campo de tamanho fixo", "medium", copia,
  "Escreva exatamente n bytes em dst. Copie até n bytes de src e complete com bytes '\\0' se src acabar antes. Retorne dst. Os vetores são separados.",
  "Write exactly n bytes to dst. Copy at most n bytes from src and pad with null bytes if src ends early. Return dst. The arrays do not overlap.",
  "char *@(char *dst, const char *src, unsigned int n)",
  """
  unsigned int n = atoi(argv[2]);
  char dst[64];
  memset(dst, '!', sizeof(dst));
  char *r = @(dst, argv[1], n);
  printf("%d|", r == dst);
  for (unsigned int i = 0; i <= n; i++)
      putchar(dst[i] ? dst[i] : '.');
  """,
  [(("rio", "5"), "1|rio..!"), (("rio", "2"), "1|ri!"), (("rio", "0"), "1|!"), (("", "2"), "1|..!")],
  """
  unsigned int i = 0;

  while (i < n && src[i])
  {
      dst[i] = src[i];
      i++;
  }
  while (i < n)
      dst[i++] = '\\0';
  return dst;
  """)

for nome, titulo, unidade, unit, condicao, corretos, errados in (
    ("is_letters_only", "Verificar se o texto só tem letras", "letras de A a Z ou a a z", "ASCII letters",
     "(*s >= 'A' && *s <= 'Z') || (*s >= 'a' && *s <= 'z')", ("AaZz", "a"), ("a1", "a-b")),
    ("is_digits_only", "Verificar se o texto só tem dígitos", "dígitos de 0 a 9", "digits 0 through 9",
     "*s >= '0' && *s <= '9'", ("0129", "0"), ("1a", "+1")),
    ("is_lowercase_text", "Verificar se o texto só tem minúsculas", "letras de a a z", "lowercase ASCII letters",
     "*s >= 'a' && *s <= 'z'", ("az", "a"), ("Az", "a3")),
    ("is_uppercase_text", "Verificar se o texto só tem maiúsculas", "letras de A a Z", "uppercase ASCII letters",
     "*s >= 'A' && *s <= 'Z'", ("AZ", "A"), ("Az", "A?")),
    ("is_visible_text", "Verificar se todos os caracteres são visíveis", "bytes ASCII de 33 a 126, inclusive", "ASCII bytes 33 through 126",
     "*s >= 33 && *s <= 126", ("!?~", "A"), ("a b", "\t")),
):
    f(nome, titulo, "easy", texto,
      f"Retorne 1 se o texto tiver apenas {unidade}. Retorne 0 se algum caractere não atender à regra. Para o texto vazio, retorne 1.",
      f"Return 1 if the string contains only {unit} and 0 if any character fails the check. Return 1 for an empty string.",
      "int @(const char *s)", 'printf("%d", @(argv[1]));',
      [*(( (s,), "1") for s in (*corretos, "")), *(( (s,), "0") for s in errados)],
      f"""
      while (*s)
      {{
          if (!({condicao}))
              return 0;
          s++;
      }}
      return 1;
      """)

for nome, titulo, pt, en, menor, maior, alvo, exemplos in (
    ("make_text_uppercase", "Transformar letras em maiúsculas", "minúsculas em maiúsculas", "lowercase to uppercase",
     "a", "z", "A", (("Ab-9", "AB-9"), ("az", "AZ"), ("XYZ", "XYZ"))),
    ("make_text_lowercase", "Transformar letras em minúsculas", "maiúsculas em minúsculas", "uppercase to lowercase",
     "A", "Z", "a", (("Ab-9", "ab-9"), ("AZ", "az"), ("xyz", "xyz"))),
):
    f(nome, titulo, "easy", texto + " para-caracteres",
      f"Converta as letras {pt} no próprio texto. Preserve os outros caracteres e retorne o ponteiro recebido.",
      f"Convert {en} in place. Preserve other characters and return the original pointer.",
      "char *@(char *s)", 'char *r = @(argv[1]); printf("%d|%s", r == argv[1], argv[1]);',
      [((a,), "1|" + b) for a, b in (*exemplos, ("", ""))],
      f"""
      int i = 0;

      while (s[i])
      {{
          if (s[i] >= '{menor}' && s[i] <= '{maior}')
              s[i] = s[i] - '{menor}' + '{alvo}';
          i++;
      }}
      return s;
      """)

f("capitalize_space_words", "Capitalizar palavras separadas por espaços", "medium", texto,
  "Trate cada trecho entre espaços como uma palavra. Passe sua primeira posição para maiúscula quando for letra. Passe as demais letras para minúscula. Faça isso no próprio texto e retorne seu endereço.",
  "Treat each space-separated run as a word. Uppercase its first character if it is a letter, and lowercase remaining letters. Modify in place and return the original address.",
  "char *@(char *s)", 'char *r = @(argv[1]); printf("%d|%s", r == argv[1], argv[1]);',
  [(("oI  MUNDO",), "1|Oi  Mundo"), (("9AB -X",), "1|9ab -x"), (("",), "1|"), (("a",), "1|A")],
  """
  int start = 1;
  int i = 0;

  while (s[i])
  {
      if (start && s[i] >= 'a' && s[i] <= 'z')
          s[i] = s[i] - 'a' + 'A';
      else if (!start && s[i] >= 'A' && s[i] <= 'Z')
          s[i] = s[i] - 'A' + 'a';
      start = s[i] == ' ';
      i++;
  }
  return s;
  """)

f("copy_line_safely", "Copiar um texto dentro da capacidade", "medium", copia,
  "Copie até capacity - 1 caracteres, acrescente o terminador e retorne o comprimento total de src. Com capacidade zero, retorne esse comprimento sem escrever em dst.",
  "Copy at most capacity - 1 characters, append a terminator, and return the full length of src. With zero capacity, return that length without writing.",
  "unsigned int @(char *dst, const char *src, unsigned int capacity)",
  'char dst[64] = "!"; unsigned int n = @(dst, argv[1], atoi(argv[2])); printf("%u|%s", n, dst);',
  [(("lago", "3"), "4|la"), (("sim", "8"), "3|sim"), (("x", "1"), "1|"), (("x", "0"), "1|!"), (("", "1"), "0|")],
  """
  unsigned int len = 0;

  while (src[len])
  {
      if (len + 1 < capacity)
          dst[len] = src[len];
      len++;
  }
  if (len < capacity)
      dst[len] = '\\0';
  else if (capacity)
      dst[capacity - 1] = '\\0';
  return len;
  """)

f("show_escaped_bytes", "Exibir bytes de controle em hexadecimal", "medium", texto + " write para-caracteres",
  "Exiba o texto. Para cada byte ASCII fora de 32 a 126, escreva uma barra invertida seguida de dois dígitos hexadecimais minúsculos. Preserve os demais bytes.",
  "Write the string. For each ASCII byte outside 32 through 126 emit a backslash and two lowercase hexadecimal digits. Preserve all other bytes.",
  "void @(const char *s)", "@(argv[1]);",
  [(("A\tB\n",), "A\\09B\\0a"), ((" abc ",), " abc "), (("",), ""), (("\x7f",), "\\7f")],
  """
  const char *hex = "0123456789abcdef";

  while (*s)
  {
      unsigned char c = (unsigned char)*s;
      char escaped[3] = {'\\\\', hex[c / 16], hex[c % 16]};

      if (c < 32 || c > 126)
          write(1, escaped, 3);
      else
          write(1, s, 1);
      s++;
  }
  """, includes="<unistd.h>", permitidas=("write",))

f("show_hex_rows", "Mostrar bytes em linhas hexadecimais", "hard", "write vetores para-caracteres",
  "Exiba os n bytes do vetor em hexadecimal minúsculo, com dois dígitos por byte. Agrupe até quatro bytes por linha, com espaços entre os bytes e uma quebra ao fim de cada linha. Para n igual a zero, a saída é vazia.",
  "Print the n array bytes in lowercase hex, two digits per byte. Group up to four bytes per line, with spaces between bytes and a newline at the end of each line. With n zero, output nothing.",
  "void @(const unsigned char *bytes, unsigned int n)",
  """
  unsigned char bytes[32];
  for (int i = 1; i < argc; i++)
      bytes[i - 1] = (unsigned char)atoi(argv[i]);
  @(bytes, (unsigned int)(argc - 1));
  """,
  [(("0", "10", "15", "16", "255"), "00 0a 0f 10\nff\n"), (("42",), "2a\n"),
   (("1", "2", "3", "4"), "01 02 03 04\n"), ((), "")],
  """
  const char *hex = "0123456789abcdef";
  unsigned int i = 0;

  while (i < n)
  {
      char digits[2] = {hex[bytes[i] / 16], hex[bytes[i] % 16]};

      if (i % 4)
          write(1, " ", 1);
      write(1, digits, 2);
      if (i % 4 == 3 || i + 1 == n)
          write(1, "\\n", 1);
      i++;
  }
  """, includes="<unistd.h>", permitidas=("write",))


v = lista.variacao
v("copy_c_string", "copy_first_word", "Copiar o trecho antes do primeiro espaço",
  "Copie para dst os caracteres de src até o primeiro espaço ou até o fim do texto. Termine a cópia com '\\0' e retorne dst. Há espaço suficiente.",
  "Copy src into dst up to its first space or end. Null-terminate the copy and return dst. There is enough space.",
  [(("rio mar",), "1|rio"), ((" sol",), "1|"), (("",), "1|"), (("sim",), "1|sim")],
  mudancas=(("while (src[i])", "while (src[i] && src[i] != ' ')"),))

v("copy_fixed_width", "copy_space_padded", "Copiar um campo preenchido com espaços",
  "Escreva exatamente n bytes em dst. Copie até n caracteres de src e complete com espaços se o texto acabar antes. Retorne dst. Os vetores são separados.",
  "Write exactly n bytes to dst. Copy at most n characters from src and pad with spaces when needed. Return dst. The arrays do not overlap.",
  [(("rio", "5"), "1|rio  !"), (("rio", "2"), "1|ri!"), (("x", "0"), "1|!"), (("", "2"), "1|  !")],
  mudancas=(("dst[i++] = '\\0';", "dst[i++] = ' ';"),))

for original, nome, titulo, antes, adicional, pt, en, exemplos in (
    ("is_letters_only", "is_letter_or_dash", "Verificar letras e hífens", "|| (*s >= 'a' && *s <= 'z')",
     "|| (*s >= 'a' && *s <= 'z') || *s == '-'", "letras ASCII ou hífens", "ASCII letters or hyphens",
     (("a-b", "1"), ("AB", "1"), ("a b", "0"), ("3", "0"))),
    ("is_digits_only", "is_binary_text", "Verificar se um texto está em binário", "*s >= '0' && *s <= '9'",
     "*s == '0' || *s == '1'", "os caracteres 0 e 1", "0 and 1",
     (("0101", "1"), ("0", "1"), ("102", "0"), ("a", "0"))),
    ("is_lowercase_text", "is_lower_or_underscore", "Verificar minúsculas e sublinhados", "*s >= 'a' && *s <= 'z'",
     "(*s >= 'a' && *s <= 'z') || *s == '_'", "letras minúsculas de a a z ou sublinhados", "lowercase ASCII letters or underscores",
     (("nome_curto", "1"), ("_", "1"), ("nomeX", "0"), ("a-", "0"))),
    ("is_uppercase_text", "is_upper_or_digit", "Verificar maiúsculas e dígitos", "*s >= 'A' && *s <= 'Z'",
     "(*s >= 'A' && *s <= 'Z') || (*s >= '0' && *s <= '9')", "letras maiúsculas de A a Z ou dígitos", "uppercase ASCII letters or digits",
     (("AZ02", "1"), ("42", "1"), ("A z", "0"), ("x", "0"))),
    ("is_visible_text", "is_printable_line", "Verificar se uma linha é imprimível", "*s >= 33",
     "*s >= 32", "bytes ASCII de 32 a 126, incluindo o espaço", "ASCII bytes from 32 to 126, including spaces",
     (("uma linha", "1"), (" ", "1"), ("x\ty", "0"), ("x\n", "0"))),
):
    v(original, nome, titulo,
      f"Retorne 1 se todos os caracteres forem {pt}, ou 0 se algum estiver fora da regra. O texto vazio vale 1.",
      f"Return 1 if all characters are {en}, or 0 if any is outside that set. The empty string yields 1.",
      [((s,), resultado) for s, resultado in (*exemplos, ("", "1"))],
      mudancas=((antes, adicional),))

v("make_text_uppercase", "uppercase_ascii_prefix", "Converter para maiúsculas até o primeiro dois-pontos",
  "Converta as letras minúsculas para maiúsculas até antes do primeiro ':'. Faça isso na cadeia recebida e retorne seu ponteiro.",
  "Uppercase lowercase letters up to but not including the first colon. Modify in place and return the original pointer.",
  [(("um:dois",), "1|UM:dois"), (("Ba3",), "1|BA3"), ((":min",), "1|:min"), (("",), "1|")],
  mudancas=(("while (s[i])", "while (s[i] && s[i] != ':')"),))

v("make_text_lowercase", "lowercase_ascii_prefix", "Converter para minúsculas até o primeiro ponto",
  "Converta as letras maiúsculas para minúsculas até antes do primeiro ponto. Preserve o restante. Altere o texto diretamente e retorne seu endereço.",
  "Lowercase uppercase letters up to but not including the first period. Keep the rest. Update the text in place and return its address.",
  [(("AB.CD",), "1|ab.CD"), (("LUA",), "1|lua"), ((".SOL",), "1|.SOL"), (("",), "1|")],
  mudancas=(("while (s[i])", "while (s[i] && s[i] != '.')"),))

v("capitalize_space_words", "capitalize_dash_words", "Capitalizar partes separadas por hífens",
  "Use o hífen para separar trechos. Passe a primeira letra de cada trecho para maiúscula se ela estiver na primeira posição. Passe as demais letras para minúscula. Retorne o endereço original.",
  "Treat hyphens as separators. Uppercase each segment's first character when it is a letter and lowercase its remaining letters. Return the original address.",
  [(("rIO--LUa",), "1|Rio--Lua"), (("a BC-dE",), "1|A bc-De"), (("-9AB",), "1|-9ab"), (("",), "1|")],
  mudancas=(("start = s[i] == ' ';", "start = s[i] == '-';"),))

v("copy_line_safely", "copy_and_count_written", "Copiar texto e contar caracteres escritos",
  "Copie no máximo capacity - 1 caracteres de src e acrescente o terminador. Retorne quantos caracteres foram copiados, sem contar o terminador. Com capacidade zero, retorne zero e preserve dst.",
  "Copy at most capacity - 1 characters from src and add a terminator. Return the count copied excluding the terminator. With zero capacity, return zero and leave dst untouched.",
  [(("lago", "3"), "2|la"), (("sim", "8"), "3|sim"), (("x", "1"), "0|"), (("x", "0"), "0|!"), (("", "1"), "0|")],
  mudancas=(("while (src[len])", "while (len + 1 < capacity && src[len])"),
           ("        if (len + 1 < capacity)\n            dst[len] = src[len];", "        dst[len] = src[len];"),
           ("if (len < capacity)\n        dst[len] = '\\0';\n    else if (capacity)\n        dst[capacity - 1] = '\\0';",
            "if (capacity)\n        dst[len] = '\\0';")))

v("show_escaped_bytes", "show_control_codes", "Mostrar códigos de controle com porcentagem",
  "Exiba o texto trocando cada byte ASCII fora de 32 a 126 por '%' e dois dígitos hexadecimais maiúsculos.",
  "Write the text, replacing each ASCII byte outside 32 through 126 with '%' and two uppercase hexadecimal digits.",
  [(("A\tB\n",), "A%09B%0A"), ((" lua ",), " lua "), (("",), ""), (("\x7f",), "%7F")],
  mudancas=(("abcdef", "ABCDEF"), (r"{'\\',", "{'%',")))

v("show_hex_rows", "show_hex_triplets", "Organizar bytes hexadecimais em trios",
  "Mostre n bytes com dois dígitos hexadecimais maiúsculos por byte. Use até três bytes por linha, um espaço entre bytes e quebra ao fim de cada linha. Para zero bytes, a saída fica vazia.",
  "Print n bytes with two uppercase hexadecimal digits per byte. Use up to three bytes per line, spaces between bytes and a newline after each line. For zero bytes emit nothing.",
  [(("1", "15", "160", "255"), "01 0F A0\nFF\n"), (("172",), "AC\n"), (("1", "2", "3"), "01 02 03\n"), ((), "")],
  mudancas=(("abcdef", "ABCDEF"), ("i % 4 == 3", "i % 3 == 2"), ("i % 4", "i % 3")))
