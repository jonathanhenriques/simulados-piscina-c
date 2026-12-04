"""Exercícios curtos para começar pelos filtros de assunto."""
from ..banco import ITEM
from .base import Lista

fundamentos = Lista("Fundamentos")
f = fundamentos.funcao
p = fundamentos.programa

f("digit_to_char", "Converter um dígito em caractere", "easy", "variaveis para-caracteres caracteres",
  "Receba um inteiro de 0 a 9. Retorne o caractere correspondente. Por exemplo, 3 produz '3'.",
  "Given an integer from 0 to 9, return its digit character. For example, 3 yields '3'.",
  "char @(int digit)", 'printf("%c", @(atoi(argv[1])));',
  [(("3",), "3"), (("0",), "0"), (("9",), "9")], "return '0' + digit;")

f("char_to_digit", "Converter um caractere em dígito", "easy", "variaveis para-numeros caracteres",
  "Receba um caractere entre '0' e '9'. Retorne seu valor como inteiro. Por exemplo, '7' produz 7.",
  "Given a character from '0' through '9', return its integer value. For example, '7' yields 7.",
  "int @(char digit)", 'printf("%d", @(argv[1][0]));',
  [(("7",), "7"), (("0",), "0"), (("9",), "9")], "return digit - '0';")

p("has_argument", "Verificar se recebeu um argumento", "easy", "variaveis argc condicoes write",
  "Use argc para verificar se o programa recebeu algum argumento além de seu nome. Escreva 'sim' se recebeu, ou 'nao' se não recebeu, com quebra de linha.",
  "Use argc to check whether there is any argument besides the program name. Print 'sim' if there is or 'nao' otherwise, followed by a newline.",
  [((), "nao\n"), (("lua",), "sim\n"), (("a", "b"), "sim\n"), (("",), "sim\n")],
  """
  #include <unistd.h>

  int main(int argc, char **argv)
  {
      (void)argv;
      if (argc > 1)
          write(1, "sim\\n", 4);
      else
          write(1, "nao\\n", 4);
      return 0;
  }
  """)

p("first_argument_letter", "Mostrar o primeiro caractere de argv[1]", "easy", "argc argv condicoes write",
  "Se houver um primeiro argumento não vazio, escreva seu primeiro caractere. Em qualquer caso, termine com uma quebra. Ignore o nome do programa.",
  "If the first argument exists and is nonempty, print its first character. Always print a final newline. Ignore the program name.",
  [(("sol",), "s\n"), ((), "\n"), (("",), "\n"), (("a", "b"), "a\n")],
  """
  #include <unistd.h>

  int main(int argc, char **argv)
  {
      if (argc > 1 && argv[1][0])
          write(1, argv[1], 1);
      write(1, "\\n", 1);
      return 0;
  }
  """)

LISTA = """
struct s_item nodes[16];
for (int i = 1; i < argc; i++)
    nodes[i - 1] = (struct s_item){atoi(argv[i]), i + 1 < argc ? &nodes[i] : NULL};
printf("%d", @(argc > 1 ? nodes : NULL));
"""

f("list_first_value", "Ler o primeiro nó", "easy", "listas-1 condicoes",
  "Retorne o valor do primeiro nó. Para uma lista vazia, retorne 0. O cabeçalho item.h já declara struct s_item.",
  "Return the value in the first node. For an empty list, return 0. The provided item.h declares struct s_item.",
  "int @(const struct s_item *first)", LISTA,
  [(("4", "8"), "4"), ((), "0"), (("-3",), "-3")],
  "if (!first)\n    return 0;\nreturn first->valor;", anexo=ITEM)

f("list_node_count", "Contar os nós da lista", "easy", "listas-1 whiles",
  "Conte os nós a partir de first. Siga proximo até chegar a NULL. Uma lista vazia tem zero nós.",
  "Count the nodes from first. Follow proximo until NULL. An empty list has zero nodes.",
  "int @(const struct s_item *first)", LISTA,
  [(("4", "8", "9"), "3"), ((), "0"), (("-3",), "1")],
  """
  int count = 0;

  while (first)
  {
      count++;
      first = first->proximo;
  }
  return count;
  """, anexo=ITEM)

f("list_add_values", "Somar os valores dos nós", "easy", "listas-2 whiles",
  "Some o campo valor de todos os nós a partir de first. Para a lista vazia, retorne zero. A soma cabe em int.",
  "Sum the values in all nodes from first. Return zero for an empty list. The sum fits an int.",
  "int @(const struct s_item *first)", LISTA,
  [(("4", "8", "-2"), "10"), ((), "0"), (("-3",), "-3"), (("0", "0"), "0")],
  """
  int sum = 0;

  while (first)
  {
      sum += first->valor;
      first = first->proximo;
  }
  return sum;
  """, anexo=ITEM)

f("increment_at_address", "Somar um ao inteiro apontado", "easy", "variaveis ponteiros-1",
  "Some 1 ao inteiro apontado por value. O resultado cabe no tipo int.",
  "Add 1 to the integer pointed to by value. The result fits in an int.",
  "void @(int *value)", 'int n = atoi(argv[1]); @(&n); printf("%d", n);',
  [(("3",), "4"), (("-1",), "0"), (("0",), "1")], "(*value)++;")
