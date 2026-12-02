"""Variações autorais para treino web, organizadas por domínio."""
import json
from pathlib import Path
from textwrap import dedent, indent

from .banco import Caso, Exercicio, funcao, programa

BANCO_WEB = {}
SOLUCOES_WEB = {}
TEMAS_WEB = {}
COBERTURA = {
    "ft_strdup": "duplicar_invertido",
    "ft_strlcat": "juntar_limitado",
}


def registrar(origens, tema, nome, solucao, *, arquivo=None):
    for origem in origens:
        if origem in COBERTURA:
            raise ValueError(f"Exercício de referência repetido: {origem}")
        COBERTURA[origem] = nome
    TEMAS_WEB.setdefault(tema, []).append(nome)
    SOLUCOES_WEB[nome] = {arquivo or f"{nome}.c": dedent(solucao).strip() + "\n"}


def func(origem, tema, nome, pt, en, assinatura, driver, casos, codigo, *,
         permitidas=(), cabecalhos="", anexo=None, preludio=""):
    prototipo = assinatura.format(nome=nome)
    funcao(nome, pt, en, prototipo, driver.replace("@", nome), casos,
           banco=BANCO_WEB, permitidas=permitidas, anexo=anexo, preludio=preludio)
    corpo = dedent(codigo).strip().replace("@", nome)
    fonte = f"{dedent(cabecalhos).strip()}\n\n" if cabecalhos else ""
    registrar((origem,) if origem else (), tema, nome, f"{fonte}{prototipo}\n{{\n{indent(corpo, '    ')}\n}}\n")


def cabecalho_ex(tema, nome, pt, en, casos, driver, solucao, *, permitidas=()):
    BANCO_WEB[nome] = Exercicio(
        nome=nome, pt=pt, en=en, permitidas=permitidas,
        casos=tuple(Caso(tuple(e), s.encode("utf-8")) for e, s in casos),
        corpo_teste=dedent(driver).strip() + "\n",
        varios_arquivos=True, obrigatorios=(nome,),
    )
    registrar((), tema, nome, solucao, arquivo=nome)


def prog(origens, tema, nome, pt, en, casos, codigo, *, sem_args=False,
         permitidas=("write",), cabecalhos="#include <unistd.h>"):
    programa(nome, pt, en, casos, banco=BANCO_WEB, permitidas=permitidas)
    assinatura = "void" if sem_args else "int argc, char **argv"
    corpo = indent(dedent(codigo).strip(), "    ")
    registrar(origens.split(), tema, nome,
              f"{dedent(cabecalhos).strip()}\n\nint main({assinatura})\n{{\n{corpo}\n    return 0;\n}}\n")


def texto(origens, nome, pt, en, casos, codigo, *,
          permitidas=("write",), cabecalhos="#include <unistd.h>"):
    """Programas de um argumento que terminam a saída com uma quebra."""
    regras_pt = " Receba um argumento e termine com quebra de linha. Com outra quantidade, escreva só a quebra."
    regras_en = " Read one argument and end with a newline. With any other count, write only the newline."
    corpo = indent(dedent(codigo).strip(), "    ")
    prog(origens, "C06", nome, pt + regras_pt, en + regras_en,
         [(args, saida + "\n") for args, saida in casos] + [((), "\n"), (("a", "b"), "\n")],
         f'if (argc == 2) {{\n    char *s = argv[1];\n{corpo}\n}}\nwrite(1, "\\n", 1);',
         permitidas=permitidas, cabecalhos=cabecalhos)


for row in json.loads(Path(__file__).with_name("desafios_reaproveitados.json").read_text(encoding="utf-8")):
    nome = row["nome"]
    if row["prototipo"]:
        funcao(nome, row["pt"], row["en"], row["prototipo"], row["driver"], row["casos"],
               banco=BANCO_WEB, permitidas=tuple(row["permitidas"]))
    else:
        programa(nome, row["pt"], row["en"], row["casos"],
                 banco=BANCO_WEB, permitidas=tuple(row["permitidas"]))
    registrar(row["origens"], row["tema"], nome, row["solucao"])


prog("hello", "C00", "hello",
     "Escreva Bem-vindo, C! e uma quebra de linha.", "Write Bem-vindo, C! and a newline.",
     [((), "Bem-vindo, C!\n")], r'write(1, "Bem-vindo, C!\n", 14);', sem_args=True)
prog("only_z", "C00", "so_y",
     "Escreva a letra y minúscula e uma quebra de linha.", "Write a lowercase y and a newline.",
     [((), "y\n")], r'write(1, "y\n", 2);', sem_args=True)

prog("aff_first_param", "C06", "mostrar_primeiro_rotulo",
     "Se houver argumentos, escreva o primeiro entre colchetes. Termine com uma quebra de linha, inclusive sem argumentos.",
     "If arguments are present, write the first inside square brackets. End with a newline, even with no arguments.",
     [((), "\n"), (("sol", "lua"), "[sol]\n"), (("",), "[]\n")], r'''
     if (argc > 1) {
         write(1, "[", 1);
         for (char *p = argv[1]; *p; ++p)
             write(1, p, 1);
         write(1, "]", 1);
     }
     write(1, "\n", 1);''')

texto("alpha_mirror", "espelho_das_minusculas",
      "Espelhe somente as letras ASCII minúsculas no alfabeto, de modo que a vire z e b vire y. Preserve os outros bytes.",
      "Mirror only ASCII lowercase letters across the alphabet, so a becomes z and b becomes y. Preserve other bytes.",
      [(("abZ-9",), "zyZ-9"), (("mno",), "nml"), (("",), "")], r'''
      for (; *s; ++s) {
          char c = *s >= 'a' && *s <= 'z' ? 'z' - (*s - 'a') : *s;
          write(1, &c, 1);
      }''')

for origem, nome, passo, dado, saida in (
    ("rot13", "rot13", 13, "Nop Kl-m!", "Abc Xy-z!"),
    ("rotone", "rotone", 1, "abZ Y-9", "bcA Z-9"),
):
    direcao = "Avance uma posição" if passo == 1 else f"Avance {passo} posições"
    english = "Shift forward by one position" if passo == 1 else f"Shift forward by {passo} positions"
    texto(origem, nome, direcao + " no alfabeto ASCII, com retorno circular e preservação da caixa. Copie os demais bytes.",
          english + " within the ASCII alphabet, wrapping around and preserving case. Copy other bytes.",
          [((dado,), saida), (("",), "")], f'''
          for (; *s; ++s) {{
              char c = *s;
              char base = c >= 'A' && c <= 'Z' ? 'A' : 'a';
              if (c >= base && c <= base + 25)
                  c = base + (c - base + {passo}) % 26;
              write(1, &c, 1);
          }}''')

texto("camel_to_snake", "camel_to_snake",
      "Converta um argumento em lowerCamelCase para snake_case. Substitua cada maiúscula por um sublinhado seguido da minúscula correspondente.",
      "Convert a lowerCamelCase argument to snake_case. Replace each uppercase letter with an underscore and the corresponding lowercase letter.",
      [(("meuMapaC",), "meu_mapa_c"), (("rio",), "rio"), (("",), "")], r'''
      for (; *s; ++s) {
          char c = *s;
          if (c >= 'A' && c <= 'Z') {
              write(1, "_", 1);
              c += 'a' - 'A';
          }
          write(1, &c, 1);
      }''')

texto("snake_to_camel", "snake_to_camel",
      "Converta snake_case para lowerCamelCase. Os sublinhados separam palavras não vazias de letras ASCII minúsculas.",
      "Convert snake_case to lowerCamelCase. Underscores separate nonempty words of lowercase ASCII letters.",
      [(("dia_de_sol",), "diaDeSol"), (("rio",), "rio"), (("",), "")], r'''
      for (; *s; ++s) {
          char c = *s;
          if (c == '_')
              c = *++s - ('a' - 'A');
          write(1, &c, 1);
      }''')

for origem, nome, separador, desc, en, esperado in (
    ("epur_str", "juntar_palavras_com_barra", "|", "uma barra vertical", "a vertical bar", "lua|e|sol"),
    ("expand_str", "separar_palavras_com_pontos", "..", "dois pontos consecutivos", "two consecutive periods", "lua..e..sol"),
):
    texto(origem, nome,
          f"Separe as palavras com {desc}. Espaços e tabulações delimitam palavras. Omita os delimitadores nas extremidades.",
          f"Join words with {en}. Spaces and tabs delimit words. Omit leading and trailing delimiters.",
          [(("  lua\t e  sol\t",), esperado), (("  ",), ""), (("lua",), "lua")], rf'''
          int encontrou = 0;
          while (*s) {{
              while (*s == ' ' || *s == '\t')
                  ++s;
              if (!*s)
                  break;
              if (encontrou)
                  write(1, "{separador}", {len(separador)});
              encontrou = 1;
              while (*s && *s != ' ' && *s != '\t')
                  write(1, s++, 1);
          }}''')

texto("last_word", "last_word",
      "Encontre a última palavra, delimitada por espaço ou tabulação, e escreva-a. Sem palavras, escreva só a quebra.",
      "Find the last word, delimited by spaces or tabs, and print it. With no words, write only the newline.",
      [(("  sol\t lua  ",), "lua"), ((" rio ",), "rio"), (("\t ",), "")], r'''
      char *end = s;
      while (*end)
          ++end;
      while (end > s && (end[-1] == ' ' || end[-1] == '\t'))
          --end;
      char *begin = end;
      while (begin > s && begin[-1] != ' ' && begin[-1] != '\t')
          --begin;
      if (end > begin)
          write(1, begin, (size_t)(end - begin));''')

texto("repeat_alpha", "repetir_letras_de_dois_em_dois",
      "Repita cada letra ASCII metade de sua posição no alfabeto, arredondando para cima. Preserve a caixa e copie os outros bytes uma vez.",
      "Repeat each ASCII letter half its alphabet position, rounded up. Preserve case and copy other bytes once.",
      [(("aBc!",), "aBcc!"), (("e-Z",), "eee-ZZZZZZZZZZZZZ"), (("",), "")], r'''
      for (; *s; ++s) {
          int numero = 1;
          if (*s >= 'a' && *s <= 'z')
              numero = (*s - 'a') / 2 + 1;
          else if (*s >= 'A' && *s <= 'Z')
              numero = (*s - 'A') / 2 + 1;
          for (int n = 0; n < numero; ++n)
              write(1, s, 1);
      }''')

texto("biggest_pal", "biggest_pal",
      "Mostre o trecho contíguo mais longo que seja um palíndromo. Em empate, use o que começa primeiro. A entrada contém até 100 letras ASCII minúsculas.",
      "Print the longest contiguous palindrome. Choose the earliest start on ties. Input contains up to 100 lowercase ASCII letters.",
      [(("abaeae",), "aba"), (("cabacdd",), "cabac"), (("xy",), "x"), (("",), "")], r'''
      int len = 0, start = 0, best = 0;
      while (s[len])
          ++len;
      for (int i = 0; i < len; ++i) {
          for (int j = i + best; j < len; ++j) {
              int left = i, right = j;
              while (left < right && s[left] == s[right]) {
                  ++left;
                  --right;
              }
              if (left >= right) {
                  start = i;
                  best = j - i + 1;
              }
          }
      }
      write(1, s + start, (size_t)best);''')

texto("count_alpha", "count_alpha",
      "Conte letras ASCII ignorando a caixa. Mostre só as presentes, em ordem alfabética, como a:2,b:1, sem espaços.",
      "Count ASCII letters ignoring case. Print only present letters, in alphabetical order, like a:2,b:1, without spaces.",
      [(("Ba-naNa!",), "a:3,b:1,n:2"), (("ZZx",), "x:1,z:2"), (("12",), "")], r'''
      unsigned count[26] = {0};
      int shown = 0;
      for (; *s; ++s) {
          char c = *s;
          if (c >= 'A' && c <= 'Z')
              c += 'a' - 'A';
          if (c >= 'a' && c <= 'z')
              ++count[c - 'a'];
      }
      for (int i = 0; i < 26; ++i) {
          if (count[i]) {
              char out[32];
              int used = snprintf(out, sizeof out, "%s%c:%u", shown ? "," : "", 'a' + i, count[i]);
              write(1, out, (size_t)used);
              shown = 1;
          }
      }''', permitidas=("snprintf", "write"), cabecalhos="#include <stdio.h>\n#include <unistd.h>")

for origem, nome, ultimo in (
    ("str_capitalizer", "inicial_de_cada_trecho", False),
    ("rstr_capitalizer", "final_de_cada_trecho", True),
):
    direcao = "última" if ultimo else "primeira"
    english = "last" if ultimo else "first"
    posicao = "(!s[1] || s[1] == '|')" if ultimo else "(s == argv[1] || s[-1] == '|')"
    texto(origem, nome,
          f"Use | para separar trechos. Deixe em maiúscula a letra da {direcao} posição de cada trecho e em minúsculas as demais letras. Preserve outros bytes.",
          f"Use | to separate segments. Uppercase the letter at the {english} position of each segment and lowercase the other letters. Preserve other bytes.",
          [(("luA|DIA||RiO",), "luA|diA||riO" if ultimo else "Lua|Dia||Rio"), (("",), "")], f'''
          for (; *s; ++s) {{
              char c = *s;
              if (c >= 'A' && c <= 'Z')
                  c += 'a' - 'A';
              if ({posicao} && c >= 'a' && c <= 'z')
                  c -= 'a' - 'A';
              write(1, &c, 1);
          }}''')

for origem, nome, ordem, saida in (
    ("rev_wstr", "palavras_do_fim_ao_inicio", "reversa", "mar/lua/sol"),
    ("rostring", "rotacionar_palavras_a_direita", "girada à direita", "mar/sol/lua"),
    ("ord_alphlong", "ordenar_palavras_por_tamanho", "por tamanho decrescente, mantendo a ordem inicial em empates", "lua/mar/sol"),
):
    if nome == "ordenar_palavras_por_tamanho":
        exemplo = ("lua m mar sol", "lua/mar/sol/m")
        extra_en = "in decreasing order of length, preserving input order on ties"
        ordenacao = '''
        for (int i = 1; i < n; ++i) {
            struct word item = words[i];
            int j = i;
            while (j > 0 && words[j - 1].len < item.len) {
                words[j] = words[j - 1];
                --j;
            }
            words[j] = item;
        }'''
        indice = "i"
    else:
        exemplo = ("  sol\tlua  mar ", saida)
        extra_en = "in reverse order" if nome == "palavras_do_fim_ao_inicio" else "rotated one position to the right"
        ordenacao = ""
        indice = "n - i - 1" if nome == "palavras_do_fim_ao_inicio" else "(i + n - 1) % n"
    texto(origem, nome,
          f"Mostre até 64 palavras em ordem {ordem}, separadas por /. Espaço e tabulação delimitam palavras.",
          f"Print up to 64 words {extra_en}, separated by /. Spaces and tabs delimit words.",
          [((exemplo[0],), exemplo[1]), (("sol",), "sol"), (("  ",), "")], rf'''
          struct word {{ char *start; size_t len; }};
          struct word words[64];
          int n = 0;
          while (*s) {{
              while (*s == ' ' || *s == '\t')
                  ++s;
              if (!*s)
                  break;
              char *start = s;
              while (*s && *s != ' ' && *s != '\t')
                  ++s;
              words[n++] = (struct word){{start, (size_t)(s - start)}};
          }}
          {dedent(ordenacao).strip()}
          for (int i = 0; i < n; ++i) {{
              struct word item = words[{indice}];
              if (i)
                  write(1, "/", 1);
              write(1, item.start, item.len);
          }}''')

prog("hidenp", "C06", "prefixo_em_subsequencia",
     "Receba dois textos. Busque os bytes iniciais do primeiro no segundo, na mesma ordem e com intervalos permitidos. "
     "Mostre SIM se todos encaixarem ou NAO se algum faltar. Termine com quebra de linha. Sem dois argumentos, mostre só a quebra.",
     "Read two strings. Match the initial bytes of the first in the second, in order, allowing gaps. "
     "Print SIM when all match, or NAO otherwise. End with a newline. Without two arguments, write only the newline.",
     [(("abc", "axbxc"), "SIM\n"), (("abcd", "xba-c"), "NAO\n"), (("", ""), "SIM\n"), ((), "\n")], '''
     if (argc != 3) {
         puts("");
         return 0;
     }
     char *buscar = argv[1];
     char *p = argv[2];
     while (*buscar && *p) {
         if (*buscar == *p)
             ++buscar;
         ++p;
     }
     puts(*buscar ? "NAO" : "SIM");
     ''', permitidas=("printf", "puts"), cabecalhos="#include <stdio.h>")

prog("wdmatch", "C06", "wdmatch",
     "Receba dois textos. Verifique se é possível escrever o primeiro texto com os caracteres do segundo, respeitando a ordem em que aparecem no segundo. Se for possível, escreva o primeiro texto seguido de quebra de linha; caso contrário, ou sem dois argumentos, não escreva nada.",
     "Read two strings and check whether it is possible to write the first string with characters from the second, respecting their order in the second string. If possible, display the first string followed by a newline; otherwise, or without two arguments, display nothing.",
     [(("faya", "fgvvfdxcacpolhyghbreda"), "faya\n"), (("faya", "fgvvfdxcacpolhyghbred"), ""),
      (("quarante deux", "qfqfsudf arzgsayns tsregfdgs sjytdekuoixq "), "quarante deux\n"),
      (("error", "rrerrrfiiljdfxjyuifrrvcoojh"), ""), ((), "")], r'''
     if (argc == 3) {
         const char *buscar = argv[1];
         const char *p = argv[2];
         while (*buscar && *p) {
             if (*buscar == *p)
                 ++buscar;
             ++p;
         }
         if (!*buscar) {
             write(1, argv[1], (size_t)(buscar - argv[1]));
             write(1, "\n", 1);
         }
     }''')

for origem, nome, ambos in (
    ("inter", "inter", True),
    ("union", "union", False),
):
    ordem = "do primeiro texto" if ambos else "do primeiro texto seguido do segundo"
    en_ordem = "of the first string" if ambos else "of the first string followed by the second"
    prog(origem, "C06", nome,
         f"Receba dois textos ASCII. Mostre uma vez cada byte presente em {'ambos' if ambos else 'pelo menos um'}. Use a ordem {ordem}. Termine com quebra de linha.",
         f"Read two ASCII strings. Print each byte appearing in {'both' if ambos else 'either'} once. Use the order {en_ordem}. End with a newline.",
         [(("padinton", "paqefwtdjetyiytjneytjoeyjnejeyj"), "padinto\n" if ambos else "padintoqefwjy\n"),
          (("aabc", "dbbaa"), "ab\n" if ambos else "abcd\n"), (("", "x"), "\n" if ambos else "x\n"), ((), "\n")], r'''
         if (argc == 3) {
             unsigned char valid[256] = {0};
             unsigned char done[256] = {0};
             for (unsigned char *p = (unsigned char *)argv[2]; *p; ++p)
                 valid[*p] = 1;
             for (int i = 1; i <= ''' + ("1" if ambos else "2") + r'''; ++i) {
                 for (unsigned char *p = (unsigned char *)argv[i]; *p; ++p) {
                     if (''' + ("valid[*p] && " if ambos else "") + r'''!done[*p]) {
                         write(1, p, 1);
                         done[*p] = 1;
                     }
                 }
             }
             (void)valid;
         }
         write(1, "\n", 1);''')

prog("brackets", "C06", "brackets",
     "Para cada argumento de até 200 bytes, escreva ok ou erro em uma linha. Verifique o encaixe de (), [] e <> e ignore os outros bytes.",
     "For each argument of up to 200 bytes, write ok or erro on its own line. Check the nesting of (), [] and <> and ignore other bytes.",
     [(("([<>])", "([)]", "<abc]", ""), "ok\nerro\nerro\nok\n"), ((), "")], r'''
     for (int i = 1; i < argc; ++i) {
         char pilha[200];
         int topo = 0, correto = 1;
         for (char *s = argv[i]; *s && correto; ++s) {
             if (*s == '(' || *s == '[' || *s == '<')
                 pilha[topo++] = *s;
             else if (*s == ')' || *s == ']' || *s == '>') {
                 char abrir = *s == ')' ? '(' : *s == ']' ? '[' : '<';
                 if (!topo || pilha[--topo] != abrir)
                     correto = 0;
             }
         }
         if (correto && !topo)
             write(1, "ok\n", 3);
         else
             write(1, "erro\n", 5);
     }''')

for origem, nome, tipo, pt, en, exemplos in (
    ("ft_rev_params", "argumentos_de_tras_para_frente", "reverse",
     "Mostre os argumentos em ordem inversa, com o prefixo # em cada linha.",
     "Print the arguments in reverse order with a # prefix on each line.",
     [(("sol", "", "mar"), "#mar\n#\n#sol\n"), ((), "")]),
    ("ft_sort_params", "argumentos_em_ordem_decrescente", "sort",
     "Mostre os argumentos em ordem ASCII decrescente, um por linha, prefixados por #.",
     "Print the arguments in descending ASCII order, one per line with a # prefix.",
     [(("z", "a", "B", "", "a"), "#z\n#a\n#a\n#B\n#\n"), ((), "")]),
):
    if tipo == "reverse":
        ordem = "for (int i = argc - 1; i > 0; --i)"
        ordenacao = ""
    else:
        ordem = "for (int i = 1; i < argc; ++i)"
        ordenacao = """
        for (int i = 2; i < argc; ++i) {
            char *item = argv[i];
            int j = i;
            while (j > 1 && strcmp(argv[j - 1], item) < 0) {
                argv[j] = argv[j - 1];
                --j;
            }
            argv[j] = item;
        }"""
    prog(origem, "C06", nome, pt, en, exemplos, f'''
         {dedent(ordenacao).strip()}
         {ordem}
             printf("#%s\\n", argv[i]);''',
         permitidas=("printf", "strcmp") if tipo == "sort" else ("printf",),
         cabecalhos="#include <stdio.h>\n#include <string.h>")

prog("paramsum", "C06", "contar_argumentos_nao_vazios",
     "Mostre quantos argumentos têm pelo menos um byte, seguidos de uma quebra de linha.",
     "Print the number of nonempty arguments followed by a newline.",
     [(("rio", "", " "), "2\n"), (("", ""), "0\n"), ((), "0\n")], r'''
     int total = 0;
     for (int i = 1; i < argc; ++i)
         total += *argv[i] != '\0';
     printf("%d\n", total);''', permitidas=("printf",), cabecalhos="#include <stdio.h>")

prog("fizzbuzz", "C00", "fizzbuzz",
     "Escreva os números de 1 a 100, um por linha. Substitua os múltiplos de 3 por fizz, os de 5 por buzz e os de ambos por fizzbuzz.",
     "Print the numbers 1 through 100, one per line. Replace multiples of 3 with fizz, multiples of 5 with buzz, and multiples of both with fizzbuzz.",
     [((), "".join((("fizz" if n % 3 == 0 else "") + ("buzz" if n % 5 == 0 else "") or str(n)) + "\n"
                   for n in range(1, 101)))], r'''
     for (int i = 1; i <= 100; ++i) {
         if (i % 3 == 0 || i % 5 == 0)
             printf("%s%s\n", i % 3 == 0 ? "fizz" : "", i % 5 == 0 ? "buzz" : "");
         else
             printf("%d\n", i);
     }''', sem_args=True, permitidas=("printf",), cabecalhos="#include <stdio.h>")


func("ft_str_is_printable", "C02", "ascii_visivel",
     "Retorne 1 se todos os bytes estiverem entre ! e ~, inclusive. O espaço comum é inválido e a string vazia é válida.",
     "Return 1 if all bytes are between ! and ~ inclusive. Spaces are invalid and the empty string is valid.",
     "int {nome}(const char *texto)", 'printf("%d", @(argv[1]));',
     [(("A~!",), "1"), (("a b",), "0"), (("\t",), "0"), (("",), "1")], r'''
     for (; *texto; ++texto)
         if ((unsigned char)*texto < 33 || (unsigned char)*texto > 126)
             return 0;
     return 1;''')

func("ft_strrev", "C02", "ft_strrev",
     "Inverta uma string no próprio vetor e retorne o ponteiro original.",
     "Reverse a string in place and return it.",
     "char *{nome}(char *str)", 'printf("%s", @(argv[1]));',
     [(("abcdef",), "fedcba"), (("lua",), "aul"), (("x",), "x"), (("",), "")], '''
     unsigned len = 0;
     while (str[len])
         ++len;
     for (unsigned i = 0; i < len / 2; ++i) {
         char tmp = str[i];
         str[i] = str[len - i - 1];
         str[len - i - 1] = tmp;
     }
     return str;''')

for origem, nome, aceita in (
    ("ft_strcspn", "antes_dos_separadores", False),
    ("ft_strspn", "prefixo_dos_permitidos", True),
    ("ft_strpbrk", "indice_de_qualquer_byte", False),
):
    indice = origem == "ft_strpbrk"
    if indice:
        pt = "Retorne o índice, a partir de zero, do primeiro byte de texto presente em conjunto. Retorne -1 se nenhum aparecer."
        en = "Return the zero-based index of the first byte of texto found in conjunto, or -1 when none matches."
        casos = [(("rio-lua", "l-"), "3"), (("rio", "xz"), "-1"), (("", "a"), "-1")]
    elif aceita:
        pt = "Retorne o comprimento do prefixo composto apenas por bytes do conjunto. Espaços interrompem o prefixo mesmo se estiverem no conjunto."
        en = "Return the length of the prefix containing only bytes from conjunto. A space ends the prefix even when present in conjunto."
        casos = [(("aba tra", "ab "), "3"), (("sol", "xyz"), "0"), (("lua", "aul"), "3")]
    else:
        pt = "Conte quantos bytes iniciais vêm antes do primeiro membro do conjunto ou de uma barra vertical. Se nenhum aparecer, retorne o tamanho do texto."
        en = "Count initial bytes before the first member of conjunto or a vertical bar. Return the string length if neither is present."
        casos = [(("abc|def", "xy"), "3"), (("abc-def", "-"), "3"), (("x", ""), "1"), (("", ""), "0")]
    atalho = "if (texto[i] == ' ') return i;" if aceita else "" if indice else "if (texto[i] == '|') return i;"
    fim = "return -1;" if indice else "return i;"
    condicao = "!*p" if aceita else "*p"
    func(origem, "C03", nome, pt, en, "int {nome}(const char *texto, const char *conjunto)",
         'printf("%d", @(argv[1], argv[2]));', casos, f'''
         int i = 0;
         for (; texto[i]; ++i) {{
             {atalho}
             const char *p = conjunto;
             while (*p && *p != texto[i])
                 ++p;
             if ({condicao})
                 return i;
         }}
         {fim}''')

func("ft_strstr", "C03", "indice_do_texto",
     "Ache a primeira ocorrência contígua de busca em texto. Retorne o índice inicial ou -1. Uma busca vazia tem índice 0.",
     "Find the first contiguous occurrence of busca in texto. Return its starting index or -1. An empty needle has index 0.",
     "int {nome}(const char *texto, const char *busca)", 'printf("%d", @(argv[1], argv[2]));',
     [(("bananada", "ana"), "1"), (("mar", "rio"), "-1"), (("sol", ""), "0"), (("", "sol"), "-1")], '''
     if (!*busca)
         return 0;
     for (int i = 0; texto[i]; ++i) {
         int j = 0;
         while (busca[j] && texto[i + j] == busca[j])
             ++j;
         if (!busca[j])
             return i;
     }
     return -1;''')

func("ft_strncmp", "C03", "comparar_prefixos_limitados",
     "Compare até n bytes de cada texto, parando nos terminadores. Retorne -1, 0 ou 1 conforme a ordem dos bytes.",
     "Compare up to n bytes of each string, stopping at the null terminators. Return -1, 0 or 1 according to byte order.",
     "int {nome}(const char *a, const char *b, unsigned n)", 'printf("%d", @(argv[1], argv[2], (unsigned)atoi(argv[3])));',
     [(("lua", "luz", "2"), "0"), (("lua", "luz", "3"), "-1"), (("sol", "so", "8"), "1"), (("z", "a", "0"), "0")], '''
     for (unsigned i = 0; i < n; ++i) {
         if (a[i] != b[i])
             return (unsigned char)a[i] < (unsigned char)b[i] ? -1 : 1;
         if (!a[i])
             break;
     }
     return 0;''')

numero = 'printf("%d", @(atoi(argv[1])));'
primo = """
static int primo(int n)
{
    if (n < 2)
        return 0;
    for (int i = 2; i <= n / i; ++i)
        if (n % i == 0)
            return 0;
    return 1;
}
"""

func("ft_find_next_prime", "C05", "primo_seguinte_estrito",
     "Retorne o menor primo estritamente superior a n. Nos testes, n não passa de 100000.",
     "Return the smallest prime strictly greater than n. Test inputs are at most 100000.",
     "int {nome}(int n)", numero, [(("-8",), "2"), (("7",), "11"), (("8",), "11"), (("100",), "101")],
     '''
     n = n < 1 ? 2 : n + 1;
     while (!primo(n))
         ++n;
     return n;''', cabecalhos=primo)

func("add_prime_sum", "C05", "somar_primos_no_intervalo",
     "Some os primos no intervalo fechado de a até b. Um intervalo invertido produz 0. Os limites são no máximo 10000.",
     "Sum the primes in the inclusive interval from a to b. A reversed interval gives 0. Bounds are at most 10000.",
     "int {nome}(int a, int b)", 'printf("%d", @(atoi(argv[1]), atoi(argv[2])));',
     [(("4", "11"), "23"), (("2", "2"), "2"), (("10", "3"), "0"), (("-8", "1"), "0")], '''
     int total = 0;
     for (int n = a < 2 ? 2 : a; n <= b; ++n)
         if (primo(n))
             total += n;
     return total;''', cabecalhos=primo)

mdc = """
static unsigned gcd(unsigned a, unsigned b)
{
    while (b) {
        unsigned resto = a % b;
        a = b;
        b = resto;
    }
    return a;
}
"""

func("lcm", "C05", "lcm",
     "Retorne o menor múltiplo comum positivo de a e b. Se um dos valores for zero, retorne 0. O resultado cabe em unsigned.",
     "Return the least positive common multiple of a and b. Return 0 if either value is zero. The result fits in unsigned.",
     "unsigned {nome}(unsigned a, unsigned b)",
     'printf("%u", @((unsigned)strtoul(argv[1], 0, 10), (unsigned)strtoul(argv[2], 0, 10)));',
     [(("4", "6"), "12"), (("3", "5"), "15"), (("0", "5"), "0"), (("1", "1"), "1")], '''
     if (!a || !b)
         return 0;
     return a / gcd(a, b) * b;''', cabecalhos=mdc)

func("pgcd", "C05", "pgcd",
     "Retorne o maior divisor comum de três unsigned. Considere que o mdc de dois zeros é zero.",
     "Return the greatest common divisor of three unsigned integers. Define the GCD of two zeroes as zero.",
     "unsigned {nome}(unsigned a, unsigned b, unsigned c)",
     'printf("%u", @((unsigned)atoi(argv[1]), (unsigned)atoi(argv[2]), (unsigned)atoi(argv[3])));',
     [(("24", "36", "60"), "12"), (("0", "15", "5"), "5"), (("0", "0", "0"), "0")],
     "return gcd(gcd(a, b), c);", cabecalhos=mdc)

func("is_power_of_2", "C08", "is_power_of_2",
     "Retorne 1 se valor for uma potência de 2 e 0 caso contrário. Considere 1 uma potência de 2.",
     "Return 1 when valor is a power of two and 0 otherwise. Treat 1 as a power of two.",
     "int {nome}(unsigned valor)", 'printf("%d", @((unsigned)strtoul(argv[1], 0, 10)));',
     [(("16",), "1"), (("1",), "1"), (("0",), "0"), (("6",), "0"), (("2147483648",), "1")],
     "return valor && !(valor & (valor - 1));")

prog("fprime", "C05", "fatores_em_ordem_descendente",
     "Receba um inteiro entre 1 e 10000 e mostre seus fatores primos do maior ao menor separados por x. Para 1, mostre 1. Termine com quebra de linha. Sem um argumento, escreva só a quebra.",
     "Read an integer from 1 to 10000 and print its prime factors from largest to smallest separated by x. Print 1 for 1. End with a newline. Without one argument, write only the newline.",
     [(("60",), "5x3x2x2\n"), (("1",), "1\n"), (("17",), "17\n"), ((), "\n")], r'''
     if (argc == 2) {
         int n = atoi(argv[1]);
         int fatores[16], count = 0;
         if (n == 1)
             fatores[count++] = n;
         for (int fator = 2; fator <= n; ++fator) {
             while (n % fator == 0) {
                 fatores[count++] = fator;
                 n /= fator;
             }
         }
         for (int i = count - 1; i >= 0; --i)
             printf("%d%s", fatores[i], i ? "x" : "");
     }
     printf("\n");''', permitidas=("atoi", "printf"), cabecalhos="#include <stdio.h>\n#include <stdlib.h>")

prog("do_op", "C06", "operar_com_palavras",
     "Receba dois inteiros e, entre eles, uma operação soma, sub, mult, div ou resto. Mostre o resultado inteiro com quebra de linha. Para operação desconhecida, divisor zero ou quantidade incorreta, mostre erro. Os valores e resultados válidos cabem em int.",
     "Read two integers with one operation between them: soma, sub, mult, div or resto. Print the integer result and a newline. Print erro for unknown operations, division by zero, or wrong argument count. Valid inputs and results fit in int.",
     [(("8", "div", "3"), "2\n"), (("-5", "resto", "3"), "-2\n"), (("2", "mult", "4"), "8\n"),
      (("5", "soma", "8"), "13\n"), (("5", "div", "0"), "erro\n"), ((), "erro\n")], r'''
     if (argc == 4) {
         int a = atoi(argv[1]), b = atoi(argv[3]), r;
         char *op = argv[2];
         if (!strcmp(op, "soma"))
             r = a + b;
         else if (!strcmp(op, "sub"))
             r = a - b;
         else if (!strcmp(op, "mult"))
             r = a * b;
         else if (b && !strcmp(op, "div"))
             r = a / b;
         else if (b && !strcmp(op, "resto"))
             r = a % b;
         else {
             puts("erro");
             return 0;
         }
         printf("%d\n", r);
     } else
         puts("erro");''', permitidas=("atoi", "strcmp", "printf", "puts"),
     cabecalhos="#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>")

prog("tab_mult", "C06", "tabuada_par",
     "Receba um inteiro e escreva apenas as multiplicações por 2, 4, 6 e 8, uma por linha, no formato 2 x n = resultado. Os produtos cabem em int. Com outra quantidade de argumentos, escreva só uma quebra.",
     "Read one integer and print only products by 2, 4, 6 and 8, one per line as 2 x n = result. Products fit in int. With another argument count, write only a newline.",
     [(("3",), "2 x 3 = 6\n4 x 3 = 12\n6 x 3 = 18\n8 x 3 = 24\n"),
      (("-1",), "2 x -1 = -2\n4 x -1 = -4\n6 x -1 = -6\n8 x -1 = -8\n"), ((), "\n")], r'''
     if (argc == 2) {
         int n = atoi(argv[1]);
         for (int i = 2; i <= 8; i += 2)
             printf("%d x %d = %d\n", i, n, i * n);
     } else
         printf("\n");''', permitidas=("atoi", "printf"), cabecalhos="#include <stdio.h>\n#include <stdlib.h>")

vetor = """
int v[32];
for (int i = 1; i < argc; ++i) {
    v[i - 1] = atoi(argv[i]);
}
"""

for origem, nome, pt, en, codigo, casos in (
    ("ft_rev_int_tab", "inverter_final_do_vetor",
     "Inverta a ordem da segunda metade do vetor, a partir de n/2. Altere o próprio vetor.",
     "Reverse the second half of the array in place, starting at n/2.",
     '''
     unsigned i = n / 2, j = n;
     while (i < j && i < --j) {
         int tmp = v[i];
         v[i++] = v[j];
         v[j] = tmp;
     }''',
     [(("1", "2", "3", "4", "5"), "1,2,5,4,3"), (("4", "7"), "4,7"), ((), "")]),
    ("ft_sort_int_tab", "ordenar_vetor_decrescente",
     "Ordene os n elementos do vetor do maior ao menor, alterando o próprio vetor.",
     "Sort the n elements of the array in place, from largest to smallest.",
     '''
     for (unsigned i = 1; i < n; ++i) {
         int valor = v[i];
         unsigned j = i;
         while (j && v[j - 1] < valor) {
             v[j] = v[j - 1];
             --j;
         }
         v[j] = valor;
     }''',
     [(("3", "-2", "5", "3"), "5,3,3,-2"), (("1", "0"), "1,0"), ((), "")]),
):
    func(origem, "C01", nome, pt, en, "void {nome}(int *v, unsigned n)", vetor + '''
    @(v, (unsigned)(argc - 1));
    for (int i = 0; i < argc - 1; ++i)
        printf("%s%d", i ? "," : "", v[i]);''', casos, codigo)

func("max", "C01", "max",
     "Retorne o maior valor do vetor. Para vetor vazio, retorne 0.",
     "Return the largest value in the array, or zero for an empty array.",
     "int {nome}(const int *v, unsigned n)", vetor + 'printf("%d", @(v, (unsigned)(argc - 1)));',
     [(("3", "5", "-2", "5"), "5"), (("-3", "-6"), "-3"), ((), "0")], '''
     if (!n)
         return 0;
     int best = v[0];
     for (unsigned i = 1; i < n; ++i)
         if (v[i] > best)
             best = v[i];
     return best;''')

func("swap_bits", "C08", "swap_bits",
     "Troque os quatro bits mais significativos com os quatro menos significativos. O byte 0x3a vira 0xa3.",
     "Swap the four most significant bits with the four least significant bits. The byte 0x3a becomes 0xa3.",
     "unsigned char {nome}(unsigned char byte)",
     'printf("%02x", (unsigned)@((unsigned char)strtoul(argv[1], 0, 16)));',
     [(("3a",), "a3"), (("ff",), "ff"), (("00",), "00"), (("a0",), "0a")],
     'return (unsigned char)((byte << 4) | (byte >> 4));')

func("print_bits", "C08", "print_bits",
     "Escreva os oito bits de byte com o mais significativo primeiro, sem separadores nem quebra de linha.",
     "Print the eight bits of byte with the most significant bit first. Omit separators and a newline.",
     "void {nome}(unsigned char byte)", '@((unsigned char)atoi(argv[1]));',
     [(("1",), "00000001"), (("18",), "00010010"), (("255",), "11111111")], '''
     for (int i = 7; i >= 0; --i) {
         char digito = '0' + ((byte >> i) & 1);
         write(1, &digito, 1);
     }''', permitidas=("write",), cabecalhos="#include <unistd.h>")

prog("print_hex", "C04", "print_hex",
     "Receba um unsigned decimal e mostre seu equivalente hexadecimal em maiúsculas depois de 0x, com quebra de linha. Aceite o zero. Sem um argumento, escreva só a quebra.",
     "Read a decimal unsigned integer and print its uppercase hexadecimal representation after 0x, followed by a newline. Accept zero. Without one argument, print only a newline.",
     [(("255",), "0xFF\n"), (("0",), "0x0\n"), (("4294967295",), "0xFFFFFFFF\n"), ((), "\n")], r'''
     if (argc == 2) {
         unsigned n = 0;
         for (const char *p = argv[1]; *p; ++p)
             n = n * 10 + (unsigned)(*p - '0');
         const char digits[] = "0123456789ABCDEF";
         char out[8];
         unsigned len = 0;
         do {
             out[len++] = digits[n % 16];
             n /= 16;
         } while (n);
         write(1, "0x", 2);
         while (len)
             write(1, &out[--len], 1);
     }
     write(1, "\n", 1);''')

func("ft_putstr_non_printable", "C02", "mostrar_bytes_escapados",
     "Escreva bytes ASCII imprimíveis como estão. Para outros bytes, mostre % seguido de duas casas hexadecimais maiúsculas. Não escreva quebra de linha extra.",
     "Print printable ASCII bytes unchanged. Display other bytes as % followed by two uppercase hexadecimal digits. Do not add a newline.",
     "void {nome}(const char *texto)", "@(argv[1]);",
     [(("a\tb\n",), "a%09b%0A"), ((" !~",), " !~"), (("\x7f",), "%7F"), (("",), "")], '''
     const char *hex = "0123456789ABCDEF";
     for (const unsigned char *p = (const unsigned char *)texto; *p; ++p) {
         if (*p >= 32 && *p < 127)
             write(1, p, 1);
         else {
             char formato[] = {'%', hex[*p >> 4], hex[*p & 15]};
             write(1, formato, sizeof formato);
         }
     }''', permitidas=("write",), cabecalhos="#include <unistd.h>")


ler_base = """
static int ler_base(const char *text, unsigned base)
{
    int negativo = *text == '-';
    unsigned total = 0;

    if (base < 2 || base > 16)
        return 0;
    if (*text == '+' || *text == '-')
        ++text;
    while (*text) {
        unsigned digito;
        if (*text >= '0' && *text <= '9')
            digito = *text - '0';
        else if (*text >= 'A' && *text <= 'F')
            digito = *text - 'A' + 10;
        else if (*text >= 'a' && *text <= 'f')
            digito = *text - 'a' + 10;
        else
            break;
        if (digito >= base)
            break;
        total = total * base + digito;
        ++text;
    }
    return negativo ? (int)(0u - total) : (int)total;
}
"""

formatar_base = """
static char *formatar(int n, unsigned base, char sinal)
{
    char inverse[32];
    unsigned magnitude = n < 0 ? 0u - (unsigned)n : (unsigned)n;
    unsigned usados = 0;
    const char digitos[] = "0123456789ABCDEF";

    if (base < 2 || base > 16)
        return NULL;
    do {
        inverse[usados++] = digitos[magnitude % base];
        magnitude /= base;
    } while (magnitude);
    char *out = malloc(usados + (sinal != 0) + 1);
    if (!out)
        return NULL;
    unsigned pos = 0;
    if (sinal)
        out[pos++] = sinal;
    while (usados)
        out[pos++] = inverse[--usados];
    out[pos] = '\\0';
    return out;
}
"""

mostrar_alocado = """
printf("%s", out ? out : "NULL");
free(out);
"""

func("ft_atoi_base", "C04", "ler_base_sem_distinguir_caixa",
     "Leia um número em base de 2 a 16, aceitando letras maiúsculas e minúsculas. Aceite um sinal inicial opcional e pare no primeiro dígito inválido. Sem dígitos ou com base inválida, retorne 0. O valor lido cabe em int.",
     "Read a number in base 2 to 16, accepting uppercase and lowercase letters. Accept an optional leading sign and stop at the first invalid digit. Return 0 with no digits or an invalid base. The value fits in int.",
     "int {nome}(const char *texto, unsigned base)", 'printf("%d", @(argv[1], (unsigned)atoi(argv[2])));',
     [(("Ff?", "16"), "255"), (("-111", "2"), "-7"), (("+52", "8"), "42"), (("9", "8"), "0"), (("A", "17"), "0")],
     "return ler_base(texto, base);", cabecalhos=ler_base)

func("ft_itoa", "C04", "ft_itoa",
     "Converta o inteiro nbr para uma string alocada terminada em '\\0'. Trate negativos, zero e todo o intervalo de int (incluindo INT_MIN e INT_MAX). Retorne NULL se a alocação falhar.",
     "Convert the integer nbr to a newly allocated null-terminated string. Handle negative numbers, zero, and the whole int range (including INT_MIN and INT_MAX). Return NULL on allocation failure.",
     "char *{nome}(int nbr)", 'char *out = @(atoi(argv[1]));' + mostrar_alocado,
     [(("0",), "0"), (("173",), "173"), (("-2147483648",), "-2147483648"), (("2147483647",), "2147483647")],
     "return formatar(nbr, 10, nbr < 0 ? '-' : 0);", permitidas=("malloc",), cabecalhos="#include <stdlib.h>\n" + formatar_base)

func("ft_itoa_base", "C04", "inteiro_em_base_maiuscula",
     "Aloque a representação de n em uma base de 2 a 16 com A a F em maiúsculas e sinal apenas para negativos. Para base inválida ou falha de alocação, retorne NULL.",
     "Allocate the base 2 to 16 representation of n with uppercase A to F and a sign for negative values only. Return NULL for an invalid base or allocation failure.",
     "char *{nome}(int n, unsigned base)", 'char *out = @(atoi(argv[1]), (unsigned)atoi(argv[2]));' + mostrar_alocado,
     [(("255", "16"), "FF"), (("-6", "2"), "-110"), (("0", "8"), "0"), (("34", "17"), "NULL")],
     "return formatar(n, base, n < 0 ? '-' : 0);", permitidas=("malloc",), cabecalhos="#include <stdlib.h>\n" + formatar_base)

func("ft_convert_base", "C04", "converter_bases_numeradas",
     "Converta o texto de origem para uma nova string, usando bases inteiras de 2 a 16. Aceite um sinal inicial e letras em qualquer caixa. Leia até um byte que não é dígito da origem. Escreva A a F em maiúsculas e use sinal somente para negativos. Sem dígitos, use 0. Retorne NULL se uma base for inválida ou se malloc falhar. O valor cabe em int.",
     "Convert the input text to a newly allocated string using integer bases from 2 to 16. Accept a leading sign and letters of either case. Stop at the first invalid digit. Use uppercase A to F and a sign only for negative values. Use 0 with no digits. Return NULL for invalid bases or allocation failure. The parsed value fits in int.",
     "char *{nome}(const char *texto, unsigned origem, unsigned destino)",
     'char *out = @(argv[1], (unsigned)atoi(argv[2]), (unsigned)atoi(argv[3]));' + mostrar_alocado,
     [(("2a", "16", "2"), "101010"), (("-111", "2", "16"), "-7"), (("+010", "2", "10"), "2"),
      (("9", "8", "16"), "0"), (("10", "1", "10"), "NULL")],
     '''
     if (origem < 2 || origem > 16)
         return NULL;
     int n = ler_base(texto, origem);
     return formatar(n, destino, n < 0 ? '-' : 0);''',
     permitidas=("malloc",), cabecalhos="#include <stdlib.h>\n" + ler_base + formatar_base)

func("ft_putnbr_base", "C04", "mostrar_numero_com_alfabeto",
     "Escreva o inteiro em uma base definida por 2 a 32 símbolos diferentes. Proíba espaço, + e - no alfabeto. Se for inválido, escreva ?. Use - antes de um valor negativo e omita a quebra de linha.",
     "Print the integer in a base defined by 2 to 32 unique symbols. Reject spaces, + and - in the alphabet. Print ? for an invalid alphabet. Prefix negative values with - and omit a newline.",
     "void {nome}(int n, const char *alfabeto)", '@(atoi(argv[1]), argv[2]);',
     [(("6", "xy"), "yyx"), (("-5", "abc"), "-bc"), (("0", "abc"), "a"), (("3", "aba"), "?"), (("4", "+x"), "?")], '''
     unsigned base = 0;
     for (; alfabeto[base]; ++base) {
         char c = alfabeto[base];
         unsigned j = 0;
         while (j < base && alfabeto[j] != c)
             ++j;
         if (base == 32 || j != base || c == ' ' || c == '+' || c == '-') {
             write(1, "?", 1);
             return;
         }
     }
     if (base < 2) {
         write(1, "?", 1);
         return;
     }
     unsigned valor = n < 0 ? 0u - (unsigned)n : (unsigned)n;
     char out[32];
     unsigned len = 0;
     if (n < 0)
         write(1, "-", 1);
     do {
         out[len++] = alfabeto[valor % base];
         valor /= base;
     } while (valor);
     while (len)
         write(1, &out[--len], 1);''', permitidas=("write",), cabecalhos="#include <unistd.h>")

func("ft_rrange", "C07", "faixa_reversa_de_dois_em_dois",
     "Aloque um vetor que começa em alto e decresce de dois em dois até o valor ficar abaixo de baixo. Grave a quantidade em tamanho. Com intervalo vazio ou falha, grave zero e retorne NULL. Os extremos estão entre -1000 e 1000.",
     "Allocate an array starting at alto and decreasing by two until a value would be below baixo. Store the element count in tamanho. For an empty range or failure, store zero and return NULL. Bounds are between -1000 and 1000.",
     "int *{nome}(int baixo, int alto, unsigned *tamanho)",
     '''
     unsigned n = 99;
     int *r = @(atoi(argv[1]), atoi(argv[2]), &n);
     printf("%u", n);
     for (unsigned i = 0; r && i < n; ++i)
         printf(",%d", r[i]);
     free(r);''',
     [(("1", "6"), "3,6,4,2"), (("-2", "2"), "3,2,0,-2"), (("4", "4"), "1,4"), (("4", "2"), "0")],
     '''
     *tamanho = 0;
     if (alto < baixo)
         return NULL;
     unsigned count = (unsigned)(alto - baixo) / 2 + 1;
     int *result = malloc(count * sizeof *result);
     if (!result)
         return NULL;
     for (unsigned i = 0; i < count; ++i)
         result[i] = alto - 2 * (int)i;
     *tamanho = count;
     return result;''', permitidas=("malloc",), cabecalhos="#include <stdlib.h>")

func("ft_ultimate_range", "C07", "faixa_fechada_por_endereco",
     "Aloque os inteiros de a a b incluindo as duas pontas e guarde o ponteiro em resultado. Retorne a quantidade. Para intervalo invertido, grave NULL e retorne 0. Em falha de alocação, grave NULL e retorne -1. Os extremos estão entre -1000 e 1000.",
     "Allocate the integers from a through b inclusive and store the pointer in resultado. Return the count. For an inverted range store NULL and return 0. On allocation failure store NULL and return -1. Bounds are between -1000 and 1000.",
     "int {nome}(int **resultado, int a, int b)",
     '''
     int *v = NULL;
     int n = @(&v, atoi(argv[1]), atoi(argv[2]));
     printf("%d", n);
     for (int i = 0; v && i < n; ++i)
         printf(",%d", v[i]);
     free(v);''',
     [(("-1", "2"), "4,-1,0,1,2"), (("5", "5"), "1,5"), (("7", "2"), "0")], '''
     *resultado = NULL;
     if (a > b)
         return 0;
     int n = b - a + 1;
     int *v = malloc((unsigned)n * sizeof *v);
     if (!v)
         return -1;
     for (int i = 0; i < n; ++i)
         v[i] = a + i;
     *resultado = v;
     return n;''', permitidas=("malloc",), cabecalhos="#include <stdlib.h>")

func("ft_range", "C07", "ft_range",
     "Aloque um vetor de inteiros preenchido com valores consecutivos que começam em start e terminam em end (incluindo start e end) e retorne um ponteiro para o primeiro elemento. Se a alocação falhar, retorne NULL.",
     "Allocate an array of integers, fill it with consecutive values beginning at start and ending at end (inclusive), and return a pointer to the first value. Return NULL on allocation failure.",
     "int *{nome}(int start, int end)",
     '''
     int *v = @(atoi(argv[1]), atoi(argv[2]));
     if (!v)
         return 1;
     long diff = (long)atoi(argv[2]) - (long)atoi(argv[1]);
     long n = (diff < 0 ? -diff : diff) + 1;
     for (long i = 0; i < n; ++i) {
         if (i)
             printf(",");
         printf("%d", v[i]);
     }
     free(v);''',
     [(("1", "3"), "1,2,3"), (("-1", "2"), "-1,0,1,2"), (("0", "0"), "0"), (("0", "-3"), "0,-1,-2,-3")], '''
     long diff = (long)end - (long)start;
     long n = (diff < 0 ? -diff : diff) + 1;
     int *v = malloc((size_t)n * sizeof *v);
     if (!v)
         return NULL;
     int step = start <= end ? 1 : -1;
     for (long i = 0; i < n; ++i)
         v[i] = (int)((long)start + i * step);
     return v;''', permitidas=("malloc",), cabecalhos="#include <stdlib.h>")

func("ft_split", "C07", "ft_split",
     "Divida a string em palavras delimitadas por espaço, tabulação ou quebra de linha e retorne um vetor de strings terminado em NULL. Se a alocação falhar, libere os blocos já alocados e retorne NULL.",
     "Split a string into words delimited by spaces, tabs, or newlines and return a NULL-terminated array of strings. If allocation fails, release earlier allocations and return NULL.",
     "char **{nome}(char *str)",
     '''
     char **vec = @(argv[1]);
     if (!vec)
         return 1;
     for (unsigned i = 0; vec[i]; ++i) {
         printf("[%s]", vec[i]);
         free(vec[i]);
     }
     free(vec);''',
     [(("  sol\tlua\nrio  ",), "[sol][lua][rio]"), (("",), ""), ((" \t\n ",), ""), (("x",), "[x]")], r'''
     unsigned segmentos = 0;
     for (const char *p = str; *p; ++p)
         if (*p != ' ' && *p != '\t' && *p != '\n' && (p == str || p[-1] == ' ' || p[-1] == '\t' || p[-1] == '\n'))
             ++segmentos;
     char **lista = malloc((segmentos + 1) * sizeof *lista);
     if (!lista)
         return NULL;
     unsigned usados = 0;
     while (*str) {
         while (*str == ' ' || *str == '\t' || *str == '\n')
             ++str;
         char *fim = str;
         while (*fim && *fim != ' ' && *fim != '\t' && *fim != '\n')
             ++fim;
         if (fim == str)
             break;
         unsigned len = (unsigned)(fim - str);
         char *parte = malloc(len + 1);
         if (!parte) {
             while (usados)
                 free(lista[--usados]);
             free(lista);
             return NULL;
         }
         for (unsigned i = 0; i < len; ++i)
             parte[i] = str[i];
         parte[len] = '\0';
         lista[usados++] = parte;
         str = fim;
     }
     lista[usados] = NULL;
     return lista;''', permitidas=("malloc", "free"), cabecalhos="#include <stdlib.h>")

func("ft_strjoin", "C07", "envolver_textos_em_colchetes",
     "Aloque a junção de n textos separados pelo caractere separador e envolva tudo em colchetes. Preserve elementos vazios. Com n zero, retorne uma string alocada com []. Se a alocação falhar, retorne NULL.",
     "Allocate the join of n strings separated by separador, wrapping it in square brackets. Preserve empty items. With n zero, return an allocated []. Return NULL on allocation failure.",
     "char *{nome}(unsigned n, const char *const *textos, char separador)",
     'char *out = @((unsigned)(argc - 2), (const char *const *)argv + 2, argv[1][0]);' + mostrar_alocado,
     [((":", "sol", "lua"), "[sol:lua]"), ((".", "a", "", "c"), "[a..c]"), (("|",), "[]")], r'''
     unsigned len = 2 + (n ? n - 1 : 0);
     for (unsigned i = 0; i < n; ++i)
         for (const char *p = textos[i]; *p; ++p)
             ++len;
     char *r = malloc(len + 1);
     if (!r)
         return NULL;
     unsigned pos = 0;
     r[pos++] = '[';
     for (unsigned i = 0; i < n; ++i) {
         if (i)
             r[pos++] = separador;
         for (const char *p = textos[i]; *p; ++p)
             r[pos++] = *p;
     }
     r[pos++] = ']';
     r[pos] = '\0';
     return r;''', permitidas=("malloc",), cabecalhos="#include <stdlib.h>")

func("moment", "C07", "idade_em_unidade_curta",
     "Aloque uma descrição da duração em segundos. Use o maior entre dia, hora, minuto e segundo que couber. Descarte a fração e escreva no formato 2 d antes, 1 h antes, 5 min antes ou 20 s antes. Para zero, use 0 s antes. Retorne NULL se a alocação falhar.",
     "Allocate a description of a duration in seconds. Use the largest fitting unit among days, hours, minutes and seconds. Discard fractions and use the form 2 d antes, 1 h antes, 5 min antes or 20 s antes. Use 0 s antes for zero. Return NULL on allocation failure.",
     "char *{nome}(unsigned segundos)", 'char *out = @((unsigned)strtoul(argv[1], 0, 10));' + mostrar_alocado,
     [(("0",), "0 s antes"), (("59",), "59 s antes"), (("65",), "1 min antes"), (("3670",), "1 h antes"), (("219000",), "2 d antes")], '''
     unsigned escalas[] = {86400, 3600, 60, 1};
     const char *sufixos[] = {"d", "h", "min", "s"};
     unsigned unidade = 0;
     while (unidade < 3 && segundos < escalas[unidade])
         ++unidade;
     char *out = malloc(32);
     if (out)
         snprintf(out, 32, "%u %s antes", segundos / escalas[unidade], sufixos[unidade]);
     return out;''', permitidas=("malloc", "snprintf"), cabecalhos="#include <stdio.h>\n#include <stdlib.h>")


LISTA = ("nos.h", """
#ifndef NOS_H
#define NOS_H
struct no {
    int valor;
    struct no *seguinte;
};
#endif
""".lstrip())
anexo_lista = {"anexo": LISTA, "cabecalhos": '#include "nos.h"'}
montar_lista = """
struct no nos[40];
for (int i = 1; i < argc; ++i) {
    nos[i - 1].valor = atoi(argv[i]);
    nos[i - 1].seguinte = i + 1 < argc ? &nos[i] : NULL;
}
struct no *head = argc > 1 ? nos : NULL;
"""
mostrar_lista = """
for (struct no *p = head; p; p = p->seguinte) {
    printf("%s%d", p == head ? "" : ",", p->valor);
}
"""

func("ft_list_size", "C12", "contar_nos_ate_o_primeiro_zero",
     "Conte os nós desde o início até o primeiro valor zero, sem contá-lo. Se não houver zero, conte a lista inteira. A lista é acíclica.",
     "Count nodes from the start up to but excluding the first zero. If no zero exists, count the entire list. The list is acyclic.",
     "unsigned {nome}(const struct no *inicio)", montar_lista + 'printf("%u", @(head));',
     [(("3", "-2", "0", "7"), "2"), (("0", "3"), "0"), (("4", "3"), "2"), ((), "0")], '''
     unsigned n = 0;
     for (; inicio && inicio->valor; inicio = inicio->seguinte)
         ++n;
     return n;''', **anexo_lista)

func("ft_list_foreach", "C12", "aplicar_funcao_a_nos_alternados",
     "Chame a função alterar com o endereço de valor dos nós de índices 0, 2, 4 e assim por diante. A lista é acíclica.",
     "Call alterar with the address of the value in nodes at indices 0, 2, 4 and so on. The list is acyclic.",
     "void {nome}(struct no *inicio, void (*alterar)(int *))",
     montar_lista + '@(head, duplicar);' + mostrar_lista,
     [(("1", "2", "3", "4", "5"), "2,2,6,4,10"), (("9",), "18"), ((), "")], '''
     int aplicar = 1;
     for (; inicio; inicio = inicio->seguinte) {
         if (aplicar)
             alterar(&inicio->valor);
         aplicar = !aplicar;
     }''', preludio="static void duplicar(int *n) { *n *= 2; }", **anexo_lista)

func("ft_list_push_front", "C12", "inserir_par_no_inicio",
     "Insira no início um nó com o valor recebido se ele for par, inclusive zero. Para ímpar ou falha de alocação, preserve a lista. O endereço do início é válido.",
     "Prepend a node with the supplied value if it is even, including zero. Preserve the list for odd values or allocation failure. The address of the head pointer is valid.",
     "void {nome}(struct no **inicio, int valor)",
     '''
     struct no initial = {7, NULL};
     struct no *head = &initial;
     if (argc == 3 && atoi(argv[2]))
         head = NULL;
     struct no *before = head;
     @(&head, atoi(argv[1]));
     ''' + mostrar_lista + '''
     if (head != before)
         free(head);''',
     [(("4",), "4,7"), (("9",), "7"), (("0", "1"), "0"), (("3", "1"), "")], '''
     if (valor % 2)
         return;
     struct no *novo = malloc(sizeof *novo);
     if (!novo)
         return;
     novo->valor = valor;
     novo->seguinte = *inicio;
     *inicio = novo;''', anexo=LISTA, permitidas=("malloc",), cabecalhos='#include <stdlib.h>\n#include "nos.h"')

func("ft_list_remove_if", "C12", "remover_nos_do_intervalo",
     "Remova e libere todos os nós cujos valores estejam no intervalo fechado de a a b. Preserve a ordem dos demais. O ponteiro para início é válido e os nós foram alocados individualmente.",
     "Unlink and free every node whose value is within the inclusive interval a to b. Preserve the order of other nodes. The head pointer address is valid and nodes are individually allocated.",
     "void {nome}(struct no **inicio, int a, int b)",
     '''
     struct no *head = NULL;
     for (int i = argc - 1; i >= 3; --i) {
         struct no *p = malloc(sizeof *p);
         if (!p)
             return 1;
         *p = (struct no){atoi(argv[i]), head};
         head = p;
     }
     @(&head, atoi(argv[1]), atoi(argv[2]));
     ''' + mostrar_lista + '''
     while (head) {
         struct no *p = head;
         head = head->seguinte;
         free(p);
     }''',
     [(("2", "4", "2", "5", "4", "4", "8"), "5,8"), (("0", "1", "0", "1"), ""),
      (("4", "2", "3", "2"), "3,2"), (("0", "4"), "")], '''
     while (*inicio) {
         struct no *atual = *inicio;
         if (atual->valor >= a && atual->valor <= b) {
             *inicio = atual->seguinte;
             free(atual);
         } else
             inicio = &atual->seguinte;
     }''', anexo=LISTA, permitidas=("free",), cabecalhos='#include <stdlib.h>\n#include "nos.h"')

func("cycle_detector", "C12", "cycle_detector",
     "Retorne quantos nós pertencem ao ciclo da lista. Retorne zero se a lista terminar em NULL. Não altere os nós.",
     "Return the number of nodes belonging to the list's cycle. Return zero for a list ending in NULL. Do not modify nodes.",
     "unsigned {nome}(const struct no *inicio)",
     '''
     struct no v[32];
     int n = atoi(argv[1]), inicio = atoi(argv[2]);
     for (int i = 0; i < n; ++i)
         v[i] = (struct no){i, i + 1 < n ? &v[i + 1] : inicio < 0 ? NULL : &v[inicio]};
     printf("%u", @(n ? v : NULL));''',
     [(("5", "2"), "3"), (("4", "0"), "4"), (("1", "0"), "1"), (("5", "-1"), "0"), (("0", "-1"), "0")], '''
     const struct no *lento = inicio, *rapido = inicio;
     while (rapido && rapido->seguinte) {
         lento = lento->seguinte;
         rapido = rapido->seguinte->seguinte;
         if (lento == rapido) {
             unsigned n = 1;
             for (rapido = rapido->seguinte; rapido != lento; rapido = rapido->seguinte)
                 ++n;
             return n;
         }
     }
     return 0;''', **anexo_lista)

func("sort_list", "C12", "sort_list",
     "Use a função comparar para ordenar de forma estável uma lista acíclica. Um resultado negativo indica que a deve vir antes de b. Religue os nós existentes e retorne o novo início. Preserve o valor de cada nó.",
     "Use comparar to stable-sort an acyclic list. A negative result means a precedes b. Relink the existing nodes and return the new head. Preserve every node's value.",
     "struct no *{nome}(struct no *inicio, int (*comparar)(int, int))",
     montar_lista + 'head = @(head, decrescente);' + mostrar_lista +
     '''
     for (int i = 1; i < argc; ++i)
         if (nos[i - 1].valor != atoi(argv[i]))
             return 1;''',
     [(("3", "6", "1", "6", "-1"), "6,6,3,1,-1"), (("12",), "12"), ((), "")], '''
     struct no *ordenada = 0;
     while (inicio) {
         struct no *atual = inicio;
         inicio = inicio->seguinte;
         struct no **pos = &ordenada;
         while (*pos && comparar((*pos)->valor, atual->valor) <= 0)
             pos = &(*pos)->seguinte;
         atual->seguinte = *pos;
         *pos = atual;
     }
     return ordenada;''',
     preludio="static int decrescente(int a, int b) { return (b > a) - (b < a); }", **anexo_lista)


func("flood_fill", "C08", "flood_fill",
     "Troque por X apenas a região ligada horizontal ou verticalmente ao byte na posição (x, y), começando por zero. Células pertencem à região se tiverem o mesmo byte inicial. A matriz tem até 16 linhas de até 16 bytes. Um ponto fora da matriz deixa tudo igual.",
     "Replace only the region connected horizontally or vertically to (x, y) with X, using zero-based coordinates. Cells belong to the region if they have the original byte. The matrix has at most 16 rows of at most 16 bytes. An out-of-bounds point leaves it unchanged.",
     "void {nome}(char **mapa, int largura, int altura, int x, int y)",
     '''
     int altura = argc - 3, largura = (int)strlen(argv[3]);
     @(argv + 3, largura, altura, atoi(argv[1]), atoi(argv[2]));
     for (int i = 3; i < argc; ++i)
         puts(argv[i]);''',
     [(("0", "0", "aab", "abb", "aba"), "XXb\nXbb\nXba\n"),
      (("0", "0", "ab", "ba"), "Xb\nba\n"), (("9", "0", "abc"), "abc\n"),
      (("0", "0", "XX", "XA"), "XX\nXA\n")],
     '''
     if (x >= 0 && x < largura && y >= 0 && y < altura && mapa[y][x] != 'X')
         preencher(mapa, largura, altura, x, y, mapa[y][x]);''', cabecalhos='''
     static void preencher(char **mapa, int w, int h, int x, int y, char alvo)
     {
         if (x < 0 || x >= w || y < 0 || y >= h || mapa[y][x] != alvo)
             return;
         mapa[y][x] = 'X';
         preencher(mapa, w, h, x - 1, y, alvo);
         preencher(mapa, w, h, x + 1, y, alvo);
         preencher(mapa, w, h, x, y - 1, alvo);
         preencher(mapa, w, h, x, y + 1, alvo);
     }''')

prog("count_island", "C10", "count_island",
     "Leia da entrada padrão um mapa retangular com até 16 linhas de 16 bytes, cada linha terminada por quebra. Ponto é água e + é terra. Conecte terra também pelas diagonais e rotule cada ilha com uma letra a partir de A, em ordem de encontro por linha. Haverá no máximo 26 ilhas. Escreva o mapa rotulado. Entrada vazia produz saída vazia.",
     "Read a rectangular map of up to 16 newline-terminated rows of up to 16 bytes. A dot is water and + is land. Connect diagonals too and label islands with letters starting at A in first-seen row order. There are at most 26 islands. Print the labeled map. Empty input produces no output.",
     [((), "A..B\n.A..\n..A.\n", "+..+\n.+..\n..+.\n"),
      ((), "AAA\n...\n", "+++\n...\n"), ((), "A.B\n...\nC.D\n", "+.+\n...\n+.+\n"), ((), "", "")], r'''
     char mapa[16][16], c;
     int height = 0, width = 0, col = 0;
     while (read(0, &c, 1) == 1) {
         if (c == '\n') {
             width = col;
             col = 0;
             ++height;
         } else
             mapa[height][col++] = c;
     }
     char label = 'A';
     for (int y = 0; y < height; ++y)
         for (int x = 0; x < width; ++x)
             if (mapa[y][x] == '+')
                 marcar(mapa, width, height, x, y, label++);
     for (int y = 0; y < height; ++y) {
         write(1, mapa[y], (size_t)width);
         write(1, "\n", 1);
     }''', sem_args=True, permitidas=("read", "write"), cabecalhos='''
     #include <unistd.h>

     static void marcar(char mapa[16][16], int w, int h, int x, int y, char label)
     {
         if (x < 0 || x >= w || y < 0 || y >= h || mapa[y][x] != '+')
             return;
         mapa[y][x] = label;
         for (int dy = -1; dy <= 1; ++dy)
             for (int dx = -1; dx <= 1; ++dx)
                 marcar(mapa, w, h, x + dx, y + dy, label);
     }''')

func("ft_ten_queens_puzzle", "C05", "seis_rainhas",
     "Com recursão, coloque seis rainhas em um tabuleiro 6 por 6 sem que duas compartilhem linha, coluna ou diagonal. Escreva cada solução em ordem lexicográfica como seis dígitos de 0 a 5, um por coluna, seguidos de uma quebra. Retorne a quantidade de soluções.",
     "Recursively place six queens on a 6 by 6 board with no shared row, column or diagonal. Print all solutions in lexical order as six digits from 0 to 5, one row per column, followed by a newline. Return the number of solutions.",
     "int {nome}(void)", 'printf("total=%d", @());',
     [((), "135024\n251403\n304152\n420531\ntotal=4")],
     "char linhas[6];\nreturn colocar(linhas, 0);", permitidas=("write",), cabecalhos=r'''
     #include <unistd.h>

     static int colocar(char linhas[6], int coluna)
     {
         if (coluna == 6) {
             write(1, linhas, 6);
             write(1, "\n", 1);
             return 1;
         }
         int total = 0;
         for (char linha = '0'; linha <= '5'; ++linha) {
             int i = 0;
             for (; i < coluna; ++i) {
                 int d = linha - linhas[i], gap = coluna - i;
                 if (!d || d == gap || d == -gap)
                     break;
             }
             if (i == coluna) {
                 linhas[coluna] = linha;
                 total += colocar(linhas, coluna + 1);
             }
         }
         return total;
     }''')

prog("brainfuck", "C08", "brainfuck",
     "Interprete um argumento como programa de fita de 128 bytes inicialmente zerados. O cursor começa no byte 0 e circula nas bordas. > e < movem o cursor, + e - alteram o byte com volta módulo 256, ponto escreve o byte, ! zera o byte e [ ] repetem enquanto o byte atual for diferente de zero. Ignore outros caracteres. Os colchetes sempre estão balanceados. Com outra quantidade de argumentos, escreva apenas uma quebra de linha.",
     "Interpret one argument as a program on a zero-filled tape of 128 bytes. The cursor starts at byte 0 and wraps at both ends. > and < move the cursor, + and - change the byte modulo 256, period prints the byte, ! sets it to zero, and [ ] loop while the current byte is nonzero. Ignore other characters. Brackets are always balanced. With another argument count, write only a newline.",
     [(("++++++++[>++++++++<-]>+.",), "A"), (("<++++++++[>++++++++<-]>++.",), "B"),
      (("+[!][+[+]]abc",), ""), ((), "\n")], r'''
     if (argc != 2) {
         write(1, "\n", 1);
         return 0;
     }
     unsigned char fita[128] = {0};
     unsigned pos = 0;
     for (const char *p = argv[1]; *p; ++p) {
         if (*p == '<')
             pos = (pos + 127) % 128;
         else if (*p == '>')
             pos = (pos + 1) % 128;
         else if (*p == '+')
             ++fita[pos];
         else if (*p == '-')
             --fita[pos];
         else if (*p == '!')
             fita[pos] = 0;
         else if (*p == '.')
             write(1, &fita[pos], 1);
         else if (*p == '[' && !fita[pos]) {
             int depth = 1;
             while (depth) {
                 ++p;
                 depth += (*p == '[') - (*p == ']');
             }
         } else if (*p == ']' && fita[pos]) {
             int depth = 1;
             while (depth) {
                 --p;
                 depth += (*p == ']') - (*p == '[');
             }
         }
     }''')

prog("infin_add", "C04", "somar_tres_numeros_longos",
     "Some exatamente três inteiros decimais não negativos de até 2000 dígitos cada, sem convertê-los para tipos inteiros nativos. Mostre a soma sem zeros iniciais e termine com quebra de linha. Mostre 0 quando a soma for zero. Com outra quantidade de argumentos, escreva só a quebra.",
     "Add exactly three nonnegative decimal integers of up to 2000 digits each, without converting the whole values to native integers. Print the sum without leading zeroes and end with a newline. Print 0 for zero. With another argument count, write only the newline.",
     [(("999999999999999999999999", "1", "2"), "1000000000000000000000002\n"),
      (("000", "0", "0000"), "0\n"), (("21", "009", "30"), "60\n"), (("9", "7"), "\n")], r'''
     if (argc == 4) {
         size_t ends[] = {strlen(argv[1]), strlen(argv[2]), strlen(argv[3])};
         char out[2002];
         size_t len = 0;
         int carry = 0;
         while (ends[0] || ends[1] || ends[2] || carry) {
             int soma = carry;
             for (int i = 0; i < 3; ++i)
                 if (ends[i])
                     soma += argv[i + 1][--ends[i]] - '0';
             out[len++] = '0' + soma % 10;
             carry = soma / 10;
         }
         while (len > 1 && out[len - 1] == '0')
             --len;
         while (len)
             write(1, &out[--len], 1);
     }
     write(1, "\n", 1);''', permitidas=("write", "strlen"),
     cabecalhos="#include <unistd.h>\n#include <string.h>")

prog("infin_mult", "C04", "multiplicar_com_digitos_agrupados",
     "Multiplique dois inteiros decimais com sinal negativo opcional e até 2000 dígitos por argumento. Não converta o número inteiro para um tipo nativo. Escreva o produto em decimal, sem zeros à esquerda, com _ a cada três dígitos contados da direita. Termine com quebra de linha. O produto zero não leva sinal. Com outra quantidade de argumentos, escreva só a quebra.",
     "Multiply two decimal integers with an optional minus sign and at most 2000 digits each. Do not convert entire values to native integers. Print the decimal product without leading zeroes, grouping digits in threes from the right using _. End with a newline. Zero has no sign. With another argument count, write only a newline.",
     [(("0012", "-0100"), "-1_200\n"), (("99", "101"), "9_999\n"), (("-00", "23"), "0\n"),
      (("12345678901234567890", "123456789"), "1_524_157_875_171_467_887_501_905_210\n"), ((), "\n")], r'''
     if (argc == 3) {
         const char *a = argv[1], *b = argv[2];
         int neg = (*a == '-') != (*b == '-');
         a += *a == '-';
         b += *b == '-';
         int na = (int)strlen(a), nb = (int)strlen(b), len = na + nb;
         int result[4000];
         for (int i = 0; i < len; ++i)
             result[i] = 0;
         for (int i = 0; i < na; ++i)
             for (int j = 0; j < nb; ++j)
                 result[i + j] += (a[na - i - 1] - '0') * (b[nb - j - 1] - '0');
         for (int i = 0; i < len - 1; ++i) {
             result[i + 1] += result[i] / 10;
             result[i] %= 10;
         }
         while (len > 1 && !result[len - 1])
             --len;
         if (neg && (len > 1 || result[0]))
             write(1, "-", 1);
         for (int i = len - 1; i >= 0; --i) {
             if (i != len - 1 && (i + 1) % 3 == 0)
                 write(1, "_", 1);
             char c = '0' + result[i];
             write(1, &c, 1);
         }
     }
     write(1, "\n", 1);''', permitidas=("write", "strlen"),
     cabecalhos="#include <unistd.h>\n#include <string.h>")

func("print_memory", "C08", "print_memory",
     "Mostre n bytes, até oito por linha. Em cada linha, os bytes viram pares hexadecimais maiúsculos separados por espaços. Acrescente um espaço, uma barra vertical e o texto ASCII. No texto, represente bytes não imprimíveis por ?. Termine cada linha com quebra. Não preencha a última linha com espaços extras.",
     "Print n bytes in rows of up to eight. Each row starts with uppercase hexadecimal byte pairs separated by spaces. Add a space, a vertical bar and the ASCII text, using ? for nonprintable bytes. End each row with a newline. Do not add padding to the last row.",
     "void {nome}(const unsigned char *bytes, unsigned n)",
     '''
     unsigned char data[64];
     unsigned n = (unsigned)strlen(argv[1]) / 2;
     for (unsigned i = 0; i < n; ++i) {
         char par[] = {argv[1][i * 2], argv[1][i * 2 + 1], 0};
         data[i] = (unsigned char)strtoul(par, 0, 16);
     }
     @(data, n);''',
     [(("4142000a",), "41 42 00 0A |AB??\n"),
      (("303132333435363741",), "30 31 32 33 34 35 36 37 |01234567\n41 |A\n"), (("",), "")], r'''
     for (unsigned i = 0; i < n; i += 8) {
         unsigned len = n - i < 8 ? n - i : 8;
         for (unsigned j = 0; j < len; ++j)
             printf("%s%02X", j ? " " : "", (unsigned)bytes[i + j]);
         printf(" |");
         for (unsigned j = 0; j < len; ++j) {
             unsigned char c = bytes[i + j];
             putchar(c >= 32 && c <= 126 ? c : '?');
         }
         putchar('\n');
     }''', permitidas=("printf", "putchar"), cabecalhos="#include <stdio.h>")

prog("rpn_calc", "C06", "rpn_calc",
     "Receba uma expressão pós-fixa em um argumento. Os termos são separados por vírgula e são inteiros decimais ou os operadores +, -, *, / e %. Aplique o operador aos dois últimos números, na ordem de chegada. Mostre o único resultado final com quebra de linha. Mostre erro se a expressão for inválida, houver divisão por zero ou sobrar mais de um número. Até 64 termos, sem espaços. Os números e resultados válidos cabem em int.",
     "Read one comma-separated postfix expression of decimal integers and +, -, *, / or %. Apply each operator to the last two numbers in their original order. Print the single result and a newline. Print erro for invalid expressions, division by zero or leftover numbers. Up to 64 tokens with no spaces. Valid numbers and results fit in int.",
     [(("8,3,-,2,*",), "10\n"), (("-9,2,/",), "-4\n"), (("7,3,%",), "1\n"),
      (("2,0,/",), "erro\n"), (("2,+",), "erro\n"), (("2,3",), "erro\n"), (("2,",), "erro\n"), ((), "erro\n")], r'''
     int stack[64], n = 0;
     if (argc == 2 && calcular(argv[1], stack, &n) && n == 1)
         printf("%d\n", stack[0]);
     else
         puts("erro");''', permitidas=("printf", "puts", "strtol"), cabecalhos=r'''
     #include <stdio.h>
     #include <stdlib.h>

     static int calcular(const char *p, int *stack, int *n)
     {
         for (;;) {
             char *end;
             long parsed = strtol(p, &end, 10);
             if (end != p && (*end == ',' || !*end)) {
                 stack[(*n)++] = (int)parsed;
                 p = end;
             } else if (*p && (p[1] == ',' || !p[1]) && *n >= 2) {
                 int b = stack[--*n], a = stack[*n - 1];
                 if (*p == '+')
                     stack[*n - 1] = a + b;
                 else if (*p == '-')
                     stack[*n - 1] = a - b;
                 else if (*p == '*')
                     stack[*n - 1] = a * b;
                 else if (*p == '/' && b)
                     stack[*n - 1] = a / b;
                 else if (*p == '%' && b)
                     stack[*n - 1] = a % b;
                 else
                     return 0;
                 ++p;
             } else
                 return 0;
             if (!*p)
                 return 1;
             ++p;
         }
     }''')

prog("str_maxlenoc", "C06", "trecho_comum_sem_distinguir_caixa",
     "Mostre o trecho contíguo mais longo presente em todos os argumentos, ignorando caixa nas letras ASCII. Preserve a escrita do primeiro texto e escolha a ocorrência inicial mais cedo em empate. Termine com quebra de linha. Sem argumentos ou sem trecho comum, escreva só a quebra. Cada texto tem no máximo 60 bytes.",
     "Print the longest contiguous substring shared by all arguments, ignoring ASCII letter case. Preserve the first argument's spelling and choose its earliest position on ties. End with a newline. With no argument or no common substring, write only the newline. Each string is at most 60 bytes.",
     [(("LuaSOL", "xluas", "LUASOL"), "LuaS\n"), (("ab", "BA", "baba"), "a\n"),
      (("C", "d"), "\n"), (("Sol",), "Sol\n"), ((), "\n")], r'''
     if (argc > 1) {
         size_t len = strlen(argv[1]), best = 0, start = 0;
         for (size_t i = 0; i < len; ++i) {
             for (size_t count = best + 1; i + count <= len; ++count) {
                 int arg = 2;
                 while (arg < argc && contem(argv[arg], argv[1] + i, count))
                     ++arg;
                 if (arg != argc)
                     break;
                 start = i;
                 best = count;
             }
         }
         write(1, argv[1] + start, best);
     }
     write(1, "\n", 1);''', permitidas=("write", "strlen"), cabecalhos='''
     #include <string.h>
     #include <unistd.h>

     static int minusc(unsigned char c)
     {
         return c >= 'A' && c <= 'Z' ? c + ('a' - 'A') : c;
     }

     static int contem(const char *s, const char *needle, size_t n)
     {
         for (; *s; ++s) {
             size_t matched = 0;
             while (matched < n && s[matched] &&
                    minusc((unsigned char)s[matched]) == minusc((unsigned char)needle[matched]))
                 ++matched;
             if (matched == n)
                 return 1;
         }
         return 0;
     }''')


prog("aff_z", "C06", "aff_z",
     "Com um texto como argumento, escreva a primeira letra 'z' minúscula encontrada seguida de quebra de linha. Se não houver 'z', escreva apenas a quebra. Se o número de argumentos não for 1, escreva 'z' seguido de quebra de linha.",
     "Take a string and display the first 'z' character it contains, followed by a newline. If the string contains no 'z', display only a newline. If the number of parameters is not 1, display 'z' followed by a newline.",
     [(("zaz sent le poney",), "z\n"), (("dubO a POIL",), "\n"), (("",), "\n"), ((), "z\n"), (("a", "b"), "z\n")], '''
     if (argc != 2) {
         write(1, "z\\n", 2);
         return 0;
     }
     for (const char *s = argv[1]; *s; ++s) {
         if (*s == 'z') {
             write(1, "z\\n", 2);
             return 0;
         }
     }
     write(1, "\\n", 1);''')

prog("search_and_replace", "C06", "search_and_replace",
     "Receba um texto, um byte a procurar e um byte de substituição. Escreva o texto trocando todas as ocorrências encontradas e termine com uma quebra de linha. Se faltarem argumentos ou se a busca ou substituição não tiver exatamente um byte, escreva somente a quebra.",
     "Read a string, a byte to find and a replacement byte. Print the string with all occurrences replaced and end with a newline. With the wrong number of arguments or a find or replacement string other than one byte, print only the newline.",
     [(("banana", "a", "o"), "bonono\n"), (("a b", " ", "-"), "a-b\n"),
      (("abc", "x", "y"), "abc\n"), (("abc", "ab", "x"), "\n"), ((), "\n")], r'''
     if (argc == 4 && argv[2][0] && !argv[2][1] && argv[3][0] && !argv[3][1]) {
         for (const char *p = argv[1]; *p; ++p) {
             char byte = *p == argv[2][0] ? argv[3][0] : *p;
             write(1, &byte, 1);
         }
     }
     write(1, "\n", 1);''')


# --- Exercícios complementares dos PDFs (C00 e C08) ---

func(None, "C00", "ft_putchar",
     "Escreva uma função que exiba o caractere passado como parâmetro usando write(1, &c, 1).",
     "Write a function that displays the character passed as a parameter using write(1, &c, 1).",
     "void {nome}(char c)", "@(argv[1][0]);",
     [(("a",), "a"), (("Z",), "Z"), (("0",), "0")],
     "write(1, &c, 1);", permitidas=("write",), cabecalhos="#include <unistd.h>")

func(None, "C00", "ft_is_negative",
     "Crie uma função que exiba 'N' se n for negativo, ou 'P' se n for positivo ou zero.",
     "Create a function that displays 'N' if n is negative, or 'P' if n is positive or null.",
     "void {nome}(int n)", "@(atoi(argv[1]));",
     [(("-1",), "N"), (("0",), "P"), (("42",), "P"), (("-2147483648",), "N")],
     'write(1, n < 0 ? "N" : "P", 1);', permitidas=("write",), cabecalhos="#include <unistd.h>")

func(None, "C00", "ft_print_comb",
     "Crie uma função que exiba todas as combinações únicas de três dígitos distintos em ordem crescente, separadas por \", \".",
     "Create a function that displays all unique combinations of three distinct digits in ascending order, separated by \", \".",
     "void {nome}(void)", "@();",
     [((), ", ".join(f"{a}{b}{c}" for a in range(10) for b in range(a + 1, 10) for c in range(b + 1, 10)))],
     '''
     for (char a = '0'; a <= '7'; ++a) {
         for (char b = a + 1; b <= '8'; ++b) {
             for (char c = b + 1; c <= '9'; ++c) {
                 char buf[3] = {a, b, c};
                 write(1, buf, 3);
                 if (!(a == '7' && b == '8' && c == '9'))
                     write(1, ", ", 2);
             }
         }
     }''', permitidas=("write",), cabecalhos="#include <unistd.h>")

func(None, "C00", "ft_print_comb2",
     "Crie uma função que exiba todas as combinações diferentes de dois números de dois dígitos distintos (XX XX) entre 00 e 99 em ordem crescente, separadas por \", \".",
     "Create a function that displays all different combinations of two two-digit numbers (XX XX) between 00 and 99 in ascending order, separated by \", \".",
     "void {nome}(void)", "@();",
     [((), ", ".join(f"{a:02d} {b:02d}" for a in range(100) for b in range(a + 1, 100)))],
     '''
     for (int a = 0; a <= 98; ++a) {
         for (int b = a + 1; b <= 99; ++b) {
             char buf[5] = {'0' + a / 10, '0' + a % 10, ' ', '0' + b / 10, '0' + b % 10};
             write(1, buf, 5);
             if (!(a == 98 && b == 99))
                 write(1, ", ", 2);
         }
     }''', permitidas=("write",), cabecalhos="#include <unistd.h>")

func(None, "C00", "ft_print_combn",
     "Crie uma função que exiba todas as combinações únicas de n dígitos distintos (0 < n < 10) em ordem crescente, separadas por \", \".",
     "Create a function that displays all unique combinations of n distinct digits (0 < n < 10) in ascending order, separated by \", \".",
     "void {nome}(int n)", "@(atoi(argv[1]));",
     [
         (("1",), "0, 1, 2, 3, 4, 5, 6, 7, 8, 9"),
         (("2",), ", ".join(f"{a}{b}" for a in range(10) for b in range(a + 1, 10))),
         (("9",), "012345678, 012345679, 012345689, 012345789, 012346789, 012356789, 012456789, 013456789, 023456789, 123456789"),
     ],
     '''
     if (n <= 0 || n >= 10)
         return;
     char buf[10];
     int pos[10];
     for (int i = 0; i < n; ++i)
         pos[i] = i;
     int primeiro = 1;
     while (1) {
         if (!primeiro)
             write(1, ", ", 2);
         primeiro = 0;
         for (int i = 0; i < n; ++i)
             buf[i] = (char)('0' + pos[i]);
         write(1, buf, (size_t)n);
         int i = n - 1;
         while (i >= 0 && pos[i] == 10 - n + i)
             --i;
         if (i < 0)
             break;
         ++pos[i];
         for (int j = i + 1; j < n; ++j)
             pos[j] = pos[j - 1] + 1;
     }''', permitidas=("write",), cabecalhos="#include <unistd.h>")

cabecalho_ex("C08", "ft.h",
             "Crie o arquivo ft.h contendo os protótipos de ft_putchar, ft_swap, ft_putstr, ft_strlen e ft_strcmp.",
             "Create ft.h containing the prototypes of ft_putchar, ft_swap, ft_putstr, ft_strlen, and ft_strcmp.",
             [((), "ok\n")],
             '''
             #include <stdio.h>
             #include "ft.h"
             void ft_putchar(char c) { (void)c; }
             void ft_swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }
             void ft_putstr(char *str) { (void)str; }
             int ft_strlen(char *str) { int n = 0; while (str[n]) ++n; return n; }
             int ft_strcmp(char *s1, char *s2) { return *s1 - *s2; }
             int main(void) {
                 int a = 1, b = 2;
                 ft_putchar('x');
                 ft_swap(&a, &b);
                 ft_putstr("ok");
                 if (ft_strlen("ab") == 2 && ft_strcmp("a", "a") == 0 && a == 2)
                     printf("ok\\n");
                 return 0;
             }''',
             '''
             #ifndef FT_H
             # define FT_H
             void ft_putchar(char c);
             void ft_swap(int *a, int *b);
             void ft_putstr(char *str);
             int ft_strlen(char *str);
             int ft_strcmp(char *s1, char *s2);
             #endif''')

cabecalho_ex("C08", "ft_boolean.h",
             "Crie ft_boolean.h para compilar o programa de teste com t_bool, TRUE, FALSE, EVEN(nbr), EVEN_MSG, ODD_MSG e SUCCESS.",
             "Create ft_boolean.h so the test program compiles with t_bool, TRUE, FALSE, EVEN(nbr), EVEN_MSG, ODD_MSG, and SUCCESS.",
             [((), "I have an even number of arguments.\n"), (("a",), "I have an odd number of arguments.\n")],
             '''
             #include "ft_boolean.h"
             void ft_putstr(char *str) { while (*str) write(1, str++, 1); }
             t_bool ft_is_even(int nbr) { return ((EVEN(nbr)) ? TRUE : FALSE); }
             int main(int argc, char **argv) {
                 (void)argv;
                 if (ft_is_even(argc - 1) == TRUE)
                     ft_putstr(EVEN_MSG);
                 else
                     ft_putstr(ODD_MSG);
                 return (SUCCESS);
             }''',
             '''
             #ifndef FT_BOOLEAN_H
             # define FT_BOOLEAN_H
             # include <unistd.h>
             typedef int t_bool;
             # define TRUE 1
             # define FALSE 0
             # define SUCCESS 0
             # define EVEN(nbr) ((nbr) % 2 == 0)
             # define EVEN_MSG "I have an even number of arguments.\\n"
             # define ODD_MSG "I have an odd number of arguments.\\n"
             #endif''')

cabecalho_ex("C08", "ft_abs.h",
             "Crie ft_abs.h definindo a macro ABS(Value) que substitui o argumento pelo seu valor absoluto.",
             "Create ft_abs.h defining the macro ABS(Value) that replaces its argument with its absolute value.",
             [(("-5",), "5\n"), (("0",), "0\n"), (("7",), "7\n")],
             '''
             #include <stdio.h>
             #include <stdlib.h>
             #include "ft_abs.h"
             int main(int argc, char **argv) {
                 (void)argc;
                 int x = atoi(argv[1]);
                 printf("%d\\n", ABS(x));
                 return 0;
             }''',
             '''
             #ifndef FT_ABS_H
             # define FT_ABS_H
             # define ABS(Value) ((Value) < 0 ? -(Value) : (Value))
             #endif''')

cabecalho_ex("C08", "ft_point.h",
             "Crie ft_point.h definindo o tipo t_point com campos inteiros x e y para compilar o programa de teste.",
             "Create ft_point.h defining t_point with integer fields x and y so the test program compiles.",
             [((), "42 21\n")],
             '''
             #include <stdio.h>
             #include "ft_point.h"
             void set_point(t_point *point) { point->x = 42; point->y = 21; }
             int main(void) {
                 t_point point;
                 set_point(&point);
                 printf("%d %d\\n", point.x, point.y);
                 return (0);
             }''',
             '''
             #ifndef FT_POINT_H
             # define FT_POINT_H
             typedef struct s_point {
                 int x;
                 int y;
             } t_point;
             #endif''')

STOCK_STR = ("ft_stock_str.h", """#ifndef FT_STOCK_STR_H
# define FT_STOCK_STR_H
typedef struct s_stock_str
{
    int size;
    char *str;
    char *copy;
} t_stock_str;
#endif
""")

func(None, "C08", "ft_strs_to_tab",
     "Crie uma função que transforme um vetor de strings av de tamanho ac em um vetor alocado de t_stock_str terminado com str = 0. Retorne NULL em caso de erro.",
     "Create a function that transforms an array of strings av of size ac into an allocated array of t_stock_str terminated with str = 0. Return NULL on error.",
     "struct s_stock_str *{nome}(int ac, char **av)",
     '''
     t_stock_str *tab = @(argc - 1, argv + 1);
     if (!tab)
         return 1;
     for (int i = 0; tab[i].str; ++i) {
         printf("[%d:%s:%s]", tab[i].size, tab[i].str, tab[i].copy);
         free(tab[i].copy);
     }
     free(tab);''',
     [(("sol", "lua"), "[3:sol:sol][3:lua:lua]"), ((), "")],
     '''
     int i = 0;
     t_stock_str *tab = malloc(sizeof(*tab) * (size_t)(ac + 1));
     if (!tab)
         return NULL;
     while (i < ac) {
         int len = 0;
         while (av[i][len])
             ++len;
         char *copy = malloc((size_t)len + 1);
         if (!copy) {
             while (i > 0)
                 free(tab[--i].copy);
             free(tab);
             return NULL;
         }
         for (int j = 0; j <= len; ++j)
             copy[j] = av[i][j];
         tab[i].size = len;
         tab[i].str = av[i];
         tab[i].copy = copy;
         ++i;
     }
     tab[i].size = 0;
     tab[i].str = 0;
     tab[i].copy = 0;
     return tab;''', permitidas=("malloc", "free"), cabecalhos="#include <stdlib.h>\n#include \"ft_stock_str.h\"", anexo=STOCK_STR)

func(None, "C08", "ft_show_tab",
     "Crie uma função que exiba cada elemento de um vetor de t_stock_str (par): str, size e copy, cada um seguido de '\\n', usando write.",
     "Create a function that displays each element of a t_stock_str array (par): str, size, and copy, each followed by '\\n', using write.",
     "void {nome}(struct s_stock_str *par)",
     '''
     t_stock_str tab[3] = {
         {3, "sol", "SOL"},
         {2, "42", "42"},
         {0, 0, 0},
     };
     @(tab);''',
     [((), "sol\n3\nSOL\n42\n2\n42\n")],
     '''
     for (int i = 0; par[i].str; ++i) {
         int len = 0;
         while (par[i].str[len])
             ++len;
         write(1, par[i].str, (size_t)len);
         write(1, "\\n", 1);
         int n = par[i].size;
         char buf[16];
         int pos = 0;
         if (n == 0)
             buf[pos++] = '0';
         else {
             unsigned u = n < 0 ? 0u - (unsigned)n : (unsigned)n;
             if (n < 0)
                 write(1, "-", 1);
             while (u) {
                 buf[pos++] = (char)('0' + u % 10);
                 u /= 10;
             }
         }
         while (pos--)
             write(1, &buf[pos], 1);
         write(1, "\\n", 1);
         len = 0;
         while (par[i].copy[len])
             ++len;
         write(1, par[i].copy, (size_t)len);
         write(1, "\\n", 1);
     }''', permitidas=("write",), cabecalhos="#include <unistd.h>\n#include \"ft_stock_str.h\"", anexo=STOCK_STR)
