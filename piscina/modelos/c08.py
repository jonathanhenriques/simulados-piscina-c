from .base import Lista

lista = Lista("C08")
h = lista.cabecalho
f = lista.funcao
topico = "headers variaveis"

h("text_tools.h", "Declarar funções em um cabeçalho", "easy", topico + " classicas",
  "Declare int text_size(const char *s) e void text_print(const char *s) em text_tools.h. Proteja o cabeçalho para que possa ser incluído duas vezes. Entregue somente as declarações.",
  "Declare int text_size(const char *s) and void text_print(const char *s) in text_tools.h. Add an include guard. Submit only the declarations.",
  """
  #include "text_tools.h"
  #include "text_tools.h"
  #include <stdio.h>
  #include <string.h>

  int main(int argc, char **argv)
  {
      int (*size)(const char *) = text_size;
      void (*show)(const char *) = text_print;
      (void)argc;
      printf("%d|", size(argv[1]));
      show(argv[1]);
      return 0;
  }

  int text_size(const char *s) { return (int)strlen(s); }
  void text_print(const char *s) { printf("%s", s); }
  """,
  [(("rio",), "3|rio"), (("",), "0|"), (("x y",), "3|x y")],
  """
  #ifndef TEXT_TOOLS_H
  #define TEXT_TOOLS_H

  int text_size(const char *s);
  void text_print(const char *s);

  #endif
  """)

h("number_kind.h", "Definir um tipo e uma regra de paridade", "easy", topico + " condicoes",
  "Crie o tipo t_number_kind com os valores NUMBER_ODD = 0 e NUMBER_EVEN = 1. Defina a macro NUMBER_KIND(n) para produzir NUMBER_EVEN para pares e NUMBER_ODD para ímpares. O teste usa inteiros sem efeitos colaterais.",
  "Define t_number_kind with NUMBER_ODD = 0 and NUMBER_EVEN = 1. Define NUMBER_KIND(n) to yield NUMBER_EVEN for even inputs and NUMBER_ODD for odd inputs. Inputs have no side effects.",
  """
  #include "number_kind.h"
  #include "number_kind.h"
  #include <stdio.h>
  #include <stdlib.h>

  int main(int argc, char **argv)
  {
      (void)argc;
      t_number_kind kind = NUMBER_KIND(atoi(argv[1]));
      printf("%d|%d|%d", NUMBER_ODD, NUMBER_EVEN, kind);
      return 0;
  }
  """,
  [(("4",), "0|1|1"), (("3",), "0|1|0"), (("-9",), "0|1|0"), (("0",), "0|1|1")],
  """
  #ifndef NUMBER_KIND_H
  #define NUMBER_KIND_H

  typedef enum e_number_kind {
      NUMBER_ODD = 0,
      NUMBER_EVEN = 1
  } t_number_kind;

  #define NUMBER_KIND(n) ((t_number_kind)((n) % 2 == 0))

  #endif
  """)

h("int_magnitude.h", "Escrever uma macro de valor absoluto", "medium", topico + " condicoes",
  "Defina MAGNITUDE(n) com o valor absoluto de n. Para este exercício, os argumentos são expressões inteiras de -10000 a 10000, sem efeitos colaterais. A macro deve funcionar dentro de outras expressões.",
  "Define MAGNITUDE(n) to yield the absolute value of n. Inputs are integer expressions from -10000 to 10000 with no side effects. The macro must work within larger expressions.",
  """
  #include "int_magnitude.h"
  #include "int_magnitude.h"
  #include <stdio.h>
  #include <stdlib.h>

  int main(int argc, char **argv)
  {
      (void)argc;
      int a = atoi(argv[1]), b = atoi(argv[2]);
      printf("%d|%d", MAGNITUDE(a + b), 2 * MAGNITUDE(a - b));
      return 0;
  }
  """,
  [(("-4", "1"), "3|10"), (("4", "1"), "5|6"), (("0", "0"), "0|0"), (("2", "5"), "7|6")],
  """
  #ifndef INT_MAGNITUDE_H
  #define INT_MAGNITUDE_H

  static inline int magnitude_value(int n)
  {
      if (n < 0)
          return -n;
      return n;
  }

  #define MAGNITUDE(n) magnitude_value(n)

  #endif
  """)

h("grid_point.h", "Declarar um ponto em um cabeçalho", "easy", topico + " estruturas",
  "Declare struct s_grid_point e o nome t_grid_point para a mesma estrutura. Ela tem os campos int row e int col, nessa ordem. Proteja o cabeçalho contra inclusão repetida.",
  "Declare struct s_grid_point and an alias t_grid_point for it. The struct contains int row followed by int col. Add an include guard.",
  """
  #include "grid_point.h"
  #include "grid_point.h"
  #include <stdio.h>
  #include <stdlib.h>

  int main(int argc, char **argv)
  {
      (void)argc;
      struct s_grid_point original = {atoi(argv[1]), atoi(argv[2])};
      t_grid_point point = original;
      printf("%d %d", point.row, point.col);
      return 0;
  }
  """,
  [(("2", "5"), "2 5"), (("-3", "0"), "-3 0"), (("0", "9"), "0 9")],
  """
  #ifndef GRID_POINT_H
  #define GRID_POINT_H

  typedef struct s_grid_point {
      int row;
      int col;
  } t_grid_point;

  #endif
  """)

REGISTRO = ("text_entry.h", """
#ifndef TEXT_ENTRY_H
#define TEXT_ENTRY_H

struct s_text_entry {
    const char *text;
    unsigned int length;
    char *copy;
};

#endif
""".strip() + "\n")

f("build_text_entries", "Montar um vetor de registros de texto", "hard", "estruturas malloc vetores",
  "Aloque n registros mais um registro final. Em cada registro, guarde o endereço original em text, o comprimento em length e uma nova cadeia com o mesmo texto em copy. No registro final, use NULL em ambos os ponteiros e zero em length. Em caso de falha, libere as alocações anteriores e retorne NULL.",
  "Allocate n records and a final sentinel. Store the original pointer in text, its length in length and a newly allocated copy in copy. Set both sentinel pointers to NULL and its length to zero. On allocation failure, release previous allocations and return NULL.",
  "struct s_text_entry *@(const char **texts, unsigned int n)",
  """
  const char *texts[32];
  unsigned int n = (unsigned int)(argc - 1);
  for (unsigned int i = 0; i < n; i++)
      texts[i] = argv[i + 1];
  struct s_text_entry *entries = @(texts, n);
  if (!entries) return 1;
  for (unsigned int i = 0; i < n; i++) {
      if (entries[i].text != texts[i] || !entries[i].copy || entries[i].copy == texts[i])
          return 2;
      printf("%u:%s:%s|", entries[i].length, entries[i].text, entries[i].copy);
      free(entries[i].copy);
  }
  printf("%d", !entries[n].text && !entries[n].copy && entries[n].length == 0);
  free(entries);
  """,
  [(("sol", "", "lua"), "3:sol:sol|0::|3:lua:lua|1"), ((), "1"), (("a b",), "3:a b:a b|1")],
  """
  struct s_text_entry *entries = malloc(((size_t)n + 1) * sizeof(*entries));
  unsigned int i = 0;

  if (!entries)
      return NULL;
  while (i < n)
  {
      unsigned int length = 0;
      char *copy;

      while (texts[i][length])
          length++;
      copy = clone(texts[i], length);
      if (!copy)
      {
          while (i)
              free(entries[--i].copy);
          free(entries);
          return NULL;
      }
      entries[i] = (struct s_text_entry){texts[i], length, copy};
      i++;
  }
  entries[n] = (struct s_text_entry){NULL, 0, NULL};
  return entries;
  """, anexo=REGISTRO, includes="<stdlib.h>", permitidas=("malloc", "free"), auxiliares="""
  static char *clone(const char *text, unsigned int n)
  {
      char *copy = malloc((size_t)n + 1);
      unsigned int i = 0;

      if (!copy)
          return NULL;
      while (i < n)
      {
          copy[i] = text[i];
          i++;
      }
      copy[n] = '\\0';
      return copy;
  }
  """)

f("show_text_entries", "Exibir um vetor de registros de texto", "hard", "estruturas write vetores para-caracteres",
  "Percorra o vetor até o registro com text igual a NULL. Para cada registro, escreva o texto original, o comprimento em decimal e a cópia em três linhas, nessa ordem. Termine cada linha com uma quebra.",
  "Walk the array until text is NULL. For each record, write three lines: original text, decimal length and copied text. Add a newline after each line.",
  "void @(const struct s_text_entry *entries)",
  """
  struct s_text_entry entries[16];
  int n = (argc - 1) / 3;
  for (int i = 0; i < n; i++)
      entries[i] = (struct s_text_entry){argv[3*i + 1], (unsigned int)atoi(argv[3*i + 2]), argv[3*i + 3]};
  entries[n] = (struct s_text_entry){NULL, 0, NULL};
  @(entries);
  """,
  [(("sol", "3", "sol", "lua", "3", "lua"), "sol\n3\nsol\nlua\n3\nlua\n"),
   (("", "0", ""), "\n0\n\n"), ((), ""), (("123456789ABC", "12", "123456789ABC"), "123456789ABC\n12\n123456789ABC\n"),
   (("teste", "5", "TESTE"), "teste\n5\nTESTE\n")],
  """
  while (entries->text)
  {
      print_line(entries->text);
      print_length(entries->length);
      write(1, "\\n", 1);
      print_line(entries->copy);
      entries++;
  }
  """, anexo=REGISTRO, includes="<unistd.h>", permitidas=("write",), auxiliares="""
  static void print_length(unsigned int length)
  {
      char digit = '0' + length % 10;

      if (length >= 10)
          print_length(length / 10);
      write(1, &digit, 1);
  }

  static void print_line(const char *text)
  {
      while (*text)
          write(1, text++, 1);
      write(1, "\\n", 1);
  }
  """)

h("char_tools.h", "Declarar funções de caracteres em um cabeçalho", "easy", topico + " classicas",
  "Declare int digit_value(char c) e char digit_char(int n) em char_tools.h. Proteja o cabeçalho para que possa ser incluído duas vezes. Entregue apenas as declarações.",
  "Declare int digit_value(char c) and char digit_char(int n) in char_tools.h. Add an include guard. Submit only the declarations.",
  """
  #include "char_tools.h"
  #include "char_tools.h"
  #include <stdio.h>
  #include <stdlib.h>

  int main(int argc, char **argv)
  {
      int (*read_digit)(char) = digit_value;
      char (*write_digit)(int) = digit_char;
      (void)argc;
      printf("%d|%c", read_digit(argv[1][0]), write_digit(atoi(argv[2])));
      return 0;
  }

  int digit_value(char c) { return c - '0'; }
  char digit_char(int n) { return '0' + n; }
  """,
  [(("4", "2"), "4|2"), (("0", "9"), "0|9"), (("7", "0"), "7|0")],
  """
  #ifndef CHAR_TOOLS_H
  #define CHAR_TOOLS_H

  int digit_value(char c);
  char digit_char(int n);

  #endif
  """)

h("multiple_status.h", "Definir um tipo para múltiplos de três", "easy", topico + " condicoes",
  "Declare o tipo t_multiple com os valores NOT_MULTIPLE = 0 e IS_MULTIPLE = 1. Defina MULTIPLE_OF_THREE(n) para escolher o valor correspondente à divisibilidade por três. Os argumentos são inteiros sem efeitos colaterais.",
  "Define t_multiple with NOT_MULTIPLE = 0 and IS_MULTIPLE = 1. Define MULTIPLE_OF_THREE(n) to select the right value according to divisibility by three. Inputs have no side effects.",
  """
  #include "multiple_status.h"
  #include "multiple_status.h"
  #include <stdio.h>
  #include <stdlib.h>

  int main(int argc, char **argv)
  {
      (void)argc;
      t_multiple result = MULTIPLE_OF_THREE(atoi(argv[1]));
      printf("%d|%d|%d", NOT_MULTIPLE, IS_MULTIPLE, result);
      return 0;
  }
  """,
  [(("12",), "0|1|1"), (("5",), "0|1|0"), (("-3",), "0|1|1"), (("0",), "0|1|1")],
  """
  #ifndef MULTIPLE_STATUS_H
  #define MULTIPLE_STATUS_H

  typedef enum e_multiple {
      NOT_MULTIPLE = 0,
      IS_MULTIPLE = 1
  } t_multiple;
  #define MULTIPLE_OF_THREE(n) ((t_multiple)((n) % 3 == 0))

  #endif
  """)

h("int_square.h", "Definir uma macro de quadrado", "easy", topico,
  "Defina INT_SQUARE(n) para calcular n multiplicado por n. Os testes usam expressões inteiras entre -100 e 100, sem efeitos colaterais. A macro deve funcionar dentro de outras operações.",
  "Define INT_SQUARE(n) to compute n times n. Tests use integer expressions from -100 to 100 without side effects. The macro must work inside other operations.",
  """
  #include "int_square.h"
  #include "int_square.h"
  #include <stdio.h>
  #include <stdlib.h>

  int main(int argc, char **argv)
  {
      (void)argc;
      int a = atoi(argv[1]), b = atoi(argv[2]);
      printf("%d|%d", INT_SQUARE(a + b), 2 * INT_SQUARE(a - b));
      return 0;
  }
  """,
  [(("2", "3"), "25|2"), (("-4", "1"), "9|50"), (("0", "0"), "0|0")],
  """
  #ifndef INT_SQUARE_H
  #define INT_SQUARE_H

  #define INT_SQUARE(n) ((n) * (n))

  #endif
  """)

h("grid_cell.h", "Declarar uma célula em um cabeçalho", "easy", topico + " estruturas",
  "Declare struct s_grid_cell e o nome t_grid_cell para a mesma estrutura. Inclua int row, int col e char mark, nessa ordem. Proteja o cabeçalho contra inclusão repetida.",
  "Declare struct s_grid_cell and its alias t_grid_cell. Include int row, int col and char mark, in that order. Add an include guard.",
  """
  #include "grid_cell.h"
  #include "grid_cell.h"
  #include <stdio.h>
  #include <stdlib.h>

  int main(int argc, char **argv)
  {
      (void)argc;
      struct s_grid_cell original = {atoi(argv[1]), atoi(argv[2]), argv[3][0]};
      t_grid_cell cell = original;
      printf("%d %d %c", cell.row, cell.col, cell.mark);
      return 0;
  }
  """,
  [(("2", "5", "X"), "2 5 X"), (("-3", "0", "."), "-3 0 ."), (("0", "9", "o"), "0 9 o")],
  """
  #ifndef GRID_CELL_H
  #define GRID_CELL_H

  typedef struct s_grid_cell {
      int row;
      int col;
      char mark;
  } t_grid_cell;

  #endif
  """)

v = lista.variacao
v("build_text_entries", "build_word_entries", "Montar registros com a primeira palavra",
  "Aloque n registros mais um registro final. Guarde o endereço original em text. Em copy, aloque apenas os caracteres até o primeiro espaço ou terminador. Em length, guarde o comprimento dessa cópia. No registro final, use NULL nos ponteiros e zero em length. Em caso de falha, libere as alocações anteriores e retorne NULL.",
  "Allocate n records plus a sentinel. Store the original pointer in text. In copy allocate only the characters before the first space or terminator, and record that length. Set the sentinel pointers to NULL and length to zero. On failure release previous allocations and return NULL.",
  [(("dois textos", "lua", ""), "4:dois textos:dois|3:lua:lua|0::|1"), ((), "1"), ((" em branco",), "0: em branco:|1")],
  mudancas=(("while (texts[i][length])", "while (texts[i][length] && texts[i][length] != ' ')"),))

v("show_text_entries", "show_bracketed_entries", "Exibir as cópias dos registros entre colchetes",
  "Percorra os registros até text igual a NULL. Em cada linha, mostre copy entre colchetes, um espaço e length em decimal. Termine cada linha com uma quebra.",
  "Walk the records until text is NULL. In each line write copy in brackets, a space and length in decimal. End each line with a newline.",
  [(("sol", "3", "sol", "lua", "2", "lu"), "[sol] 3\n[lu] 2\n"), (("", "0", ""), "[] 0\n"), ((), ""),
   (("0123456789AB", "12", "0123456789AB"), "[0123456789AB] 12\n")],
  mudancas=(('static void print_line(const char *text)\n{\n    while (*text)\n        write(1, text++, 1);\n    write(1, "\\n", 1);\n}\n\n', ''),
           ('print_line(entries->text);\n        print_length(entries->length);\n        write(1, "\\n", 1);\n        print_line(entries->copy);',
            'const char *copy = entries->copy;\n\n        write(1, "[", 1);\n        while (*copy)\n            write(1, copy++, 1);\n        write(1, "] ", 2);\n        print_length(entries->length);\n        write(1, "\\n", 1);')))
