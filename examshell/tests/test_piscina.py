"""Regressões de correção, persistência e uso pelo terminal."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from piscina.banco import BANCO, PERFIS
from piscina.corretor import corrigir
from piscina.sessao import sortear


class CorrecaoTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.pasta = Path(self.temp.name)
        self.ex = BANCO["hello"]
        self.arquivo = self.pasta / "hello.c"

    def corrigir_codigo(self, texto):
        self.arquivo.write_text(texto, encoding="utf-8")
        return corrigir(self.ex, self.pasta)

    def test_arquivo_ausente_indica_destino(self):
        resultado = corrigir(self.ex, self.pasta)
        self.assertFalse(resultado.passou)
        self.assertIn(str(self.pasta), resultado.detalhe)
        self.assertIn("hello.c", resultado.detalhe)

    def test_erro_de_compilacao_aponta_arquivo_linha_e_coluna(self):
        resultado = self.corrigir_codigo("int main(void) {\n    return nome_invalido;\n}\n")
        self.assertFalse(resultado.passou)
        self.assertIn(f"{self.arquivo}, linha 2, coluna 12", resultado.detalhe)
        self.assertIn("nome_invalido", resultado.detalhe)

    def test_trace_explica_a_quebra_de_linha(self):
        resultado = self.corrigir_codigo('#include <unistd.h>\nint main(void) { write(1, "Hello World!", 12); }')
        self.assertFalse(resultado.passou)
        self.assertIn(r'Esperado  "Hello World!\n"', resultado.detalhe)
        self.assertIn('Recebido  "Hello World!"', resultado.detalhe)
        self.assertIn("quebra de linha esperada", resultado.detalhe)

    def test_funcao_nao_permitida_fica_visivel(self):
        resultado = self.corrigir_codigo('#include <stdio.h>\nint main(void) { puts("Hello World!"); }')
        self.assertFalse(resultado.passou)
        self.assertIn("Função externa fora da lista permitida", resultado.titulo)
        self.assertIn("puts", resultado.detalhe)

    def test_timeout_do_programa(self):
        resultado = self.corrigir_codigo("int main(void) { for (;;) {} }")
        self.assertFalse(resultado.passou)
        self.assertEqual(resultado.titulo, "Tempo de execução excedido.")

    def test_prototipo_e_entrega_composta(self):
        (self.pasta / "ft_strlen.c").write_text(
            "int ft_strlen(char *s) { int n = 0; while (s[n]) ++n; return n; }"
        )
        self.assertTrue(corrigir(BANCO["ft_strlen"], self.pasta).passou)
        self.arquivo.write_text("int hello(void) { return 0; }")
        resultado = corrigir(self.ex, self.pasta)
        self.assertFalse(resultado.passou)
        self.assertIn("montar o executável", resultado.titulo)
        (self.pasta / "ft_strlen.c").unlink()
        (self.pasta / "ops.h").write_text("int somar(int a, int b);")
        (self.pasta / "ops.c").write_text("int somar(int a, int b) { return a + b; }")
        self.arquivo.write_text('''
#include "ops.h"
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    if (argc != 4) { printf("\\n"); return 0; }
    int a = atoi(argv[1]), b = atoi(argv[3]), r = 0;
    switch (argv[2][0]) {
    case '+': r = somar(a, b); break;
    case '-': r = a - b; break;
    case '*': r = a * b; break;
    case '/': r = a / b; break;
    case '%': r = a % b; break;
    }
    printf("%d\\n", r);
    return 0;
}
''')
        self.assertTrue(corrigir(BANCO["do_op"], self.pasta).passou)


class SessaoTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.pasta = Path(self.temp.name)

    def terminal(self, comandos):
        return subprocess.run(
            [sys.executable, "-B", "-m", "piscina", "--workspace", str(self.pasta)],
            input=comandos, capture_output=True, text=True, timeout=10, check=True,
        ).stdout

    def test_catalogo_e_sorteio(self):
        self.assertEqual(len(BANCO), 45)
        self.assertEqual(sum(len(p.split()) for perfil in PERFIS for p in perfil[4]), 106)
        for perfil in PERFIS:
            _, _, pontos, niveis, grupos = perfil
            for _ in range(25):
                ordem = sortear(perfil)
                self.assertEqual(len(set(ordem)), niveis)
                self.assertTrue(all(n in grupos[i * (len(grupos) - 1) // (niveis - 1)].split()
                                    for i, n in enumerate(ordem)))
            self.assertGreaterEqual(niveis * pontos, 100)

    def test_encaminha_para_prova_sem_menu(self):
        output = self.terminal("\nfinish\ns\n")
        self.assertIn("Comandos da prova", output)
        self.assertIn("Nível 0", output)
        self.assertIn("Prova de C · Encerrada", output)
        self.assertNotIn("Escolha uma opção", output)
        self.assertNotIn("Usuário", output)



if __name__ == "__main__":
    unittest.main()
