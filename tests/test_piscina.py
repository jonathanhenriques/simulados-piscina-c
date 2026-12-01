"""Regressões de correção, persistência e uso pelo terminal."""
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

from piscina.catalogo import BANCO, ESTUDO, EXAMES, MODULOS, PERFIS, grupos_do_perfil
from piscina.corretor import corrigir
from piscina.idioma import idioma
from piscina.sessao import criar, ler, preparar, salvar, sortear


class CorrecaoTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.pasta = Path(self.temp.name)
        self.ex = BANCO["linha_de_onda"]
        self.arquivo = self.pasta / "linha_de_onda.c"

    def corrigir_codigo(self, texto):
        self.arquivo.write_text(texto, encoding="utf-8")
        return corrigir(self.ex, self.pasta)

    def test_arquivo_ausente_indica_destino(self):
        resultado = corrigir(self.ex, self.pasta)
        self.assertFalse(resultado.passou)
        self.assertIn(str(self.pasta), resultado.detalhe)
        self.assertIn("linha_de_onda.c", resultado.detalhe)

    def test_erro_de_compilacao_aponta_arquivo_linha_e_coluna(self):
        resultado = self.corrigir_codigo("int main(void) {\n    return nome_invalido;\n}\n")
        self.assertFalse(resultado.passou)
        self.assertIn(f"{self.arquivo}, linha 2, coluna 12", resultado.detalhe)
        self.assertIn("nome_invalido", resultado.detalhe)

    def test_trace_explica_a_quebra_de_linha(self):
        resultado = self.corrigir_codigo('#include <unistd.h>\nint main(void) { write(1, "~.~.~", 5); }')
        self.assertFalse(resultado.passou)
        self.assertIn(r'Esperado  "~.~.~\n"', resultado.detalhe)
        self.assertIn('Recebido  "~.~.~"', resultado.detalhe)
        self.assertIn("quebra de linha esperada", resultado.detalhe)

    def test_trace_em_ingles_preserva_diagnostico_e_local(self):
        contexto = idioma.set("en")
        self.addCleanup(idioma.reset, contexto)
        resultado = self.corrigir_codigo("int main(void) {\n    return nome_invalido;\n}\n")
        self.assertEqual(resultado.titulo, "Compilation error.")
        self.assertIn(f"{self.arquivo}, line 2, column 12", resultado.detalhe)
        self.assertIn("nome_invalido", resultado.detalhe)

    def test_funcao_nao_permitida_fica_visivel(self):
        resultado = self.corrigir_codigo('#include <stdio.h>\nint main(void) { puts("~.~.~"); }')
        self.assertFalse(resultado.passou)
        self.assertIn("Função externa fora da lista permitida", resultado.titulo)
        self.assertIn("puts", resultado.detalhe)

    def test_timeout_do_programa(self):
        resultado = self.corrigir_codigo("int main(void) { for (;;) {} }")
        self.assertFalse(resultado.passou)
        self.assertEqual(resultado.titulo, "Tempo de execução excedido.")

    def test_prototipo_e_entrega_composta(self):
        prefixo = self.pasta / "prefixo_comum.c"
        prefixo.write_text(
            "unsigned int prefixo_comum(const char *a, const char *b) {"
            " unsigned n = 0; while (a[n] && a[n] == b[n]) ++n; return n; }"
        )
        self.assertTrue(corrigir(BANCO["prefixo_comum"], self.pasta).passou)
        self.arquivo.write_text("int linha_de_onda(void) { return 0; }")
        resultado = corrigir(self.ex, self.pasta)
        self.assertFalse(resultado.passou)
        self.assertIn("montar o executável", resultado.titulo)

        composto = BANCO["relatorio_de_pares"]
        (self.pasta / "main.c").write_text(r'''#include "par.h"
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int count = 0;
    for (int i = 1; i < argc; ++i) count += eh_par(atoi(argv[i]));
    printf("%d\n", count);
    return 0;
}
''')
        (self.pasta / "par.h").write_text("int eh_par(int n);")
        faltou = corrigir(composto, self.pasta)
        self.assertIn("par.c", faltou.detalhe)
        self.assertFalse(faltou.conta_como_erro)
        (self.pasta / "par.c").write_text('int eh_par(int n) { return n % 2 == 0; }')
        self.arquivo.unlink()
        prefixo.unlink()
        self.assertTrue(corrigir(composto, self.pasta).passou)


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
        self.assertEqual(len(MODULOS), 14)
        self.assertTrue(all(len(exercicios) >= 2 for _, exercicios in MODULOS.values()))
        self.assertEqual({n for _, nomes in MODULOS.values() for n in nomes}, set(ESTUDO))
        self.assertEqual(set(BANCO), set(ESTUDO) | set(EXAMES))
        self.assertEqual({n for perfil in PERFIS for grupo in grupos_do_perfil(perfil) for n in grupo}, set(EXAMES))
        for perfil in PERFIS:
            pontos = perfil[2]
            grupos = grupos_do_perfil(perfil)
            niveis = len(grupos)
            for _ in range(25):
                ordem = sortear(perfil)
                self.assertEqual(len(set(ordem)), niveis)
                self.assertTrue(all(n in grupos[i] for i, n in enumerate(ordem)))
            self.assertGreaterEqual(niveis * pontos, 100)

    def test_login_enunciado_bilingue_e_entrega_direta_no_terminal(self):
        output = self.terminal("exame\nexame\nexam\nexemm\n2\n1\n1\n3\n1\nsubject en\nexit\n0\n")
        self.assertIn("Usuário ou senha incorretos", output)
        self.assertIn("Print three tildes separated by periods", output)
        sessao = next((self.pasta / "sessoes").iterdir())
        self.assertTrue((sessao / "subjects/linha_de_onda/subject.pt.txt").is_file())
        arquivo = sessao / "rendu/linha_de_onda/linha_de_onda.c"
        arquivo.write_text('#include <unistd.h>\nint main(void) { write(1, "~.~.~\\n", 6); }')
        output = self.terminal("exam\nexemm\n4\n1\ngrademe\n0\n")
        self.assertIn("Entrega aprovada", output)
        self.assertFalse((sessao / "sessao.json").exists())
        self.assertTrue(arquivo.exists())
        self.assertEqual(len(list((sessao / "traces").glob("*.txt"))), 1)

    def test_sessao_expirada_preserva_trabalho_e_impede_nova_correcao(self):
        pasta, sessao = criar(self.pasta, "Exam 00", ["linha_de_onda"], pontos=10, minutos=240)
        _, entrega = preparar(pasta, BANCO["linha_de_onda"])
        codigo = entrega / "linha_de_onda.c"
        codigo.write_text("int main(void) { return 0; }")
        trace = pasta / "traces" / "tentativa.txt"
        trace.write_text("Tentativa anterior")
        sessao.prazo = time.time() - 1
        salvar(pasta, sessao)
        output = self.terminal("exam\nexemm\n4\n0\n")
        self.assertIn("terminou pelo prazo", output)
        self.assertFalse((pasta / "sessao.json").exists())
        self.assertTrue(codigo.is_file())
        self.assertEqual(trace.read_text(), "Tentativa anterior")
        self.assertEqual(len(list((pasta / "traces").glob("*.txt"))), 1)


    def test_modulo_troca_apos_tres_erros_e_preserva_a_entrega(self):
        self.terminal("exam\nexemm\n1\n1\n1\ngrademe\ngrademe\ngrademe\nexit\n0\n")
        pasta = next((self.pasta / "sessoes").iterdir())
        sessao = ler(pasta / "sessao.json")
        self.assertEqual(sessao.erros_seguidos, 0)
        entrega = pasta / "rendu/barras_em_tres_linhas/barras_em_tres_linhas.c"
        entrega.write_text("int main(void) { return 0; }")
        output = self.terminal("exam\nexemm\n4\n1\ngrademe\ngrademe\ngrademe\ns\nexit\n0\n")
        self.assertEqual(output.count("Três erros seguidos"), 1)
        self.assertIn("Exercício atual  desenhar_degraus", output)
        self.assertTrue(entrega.is_file())
        self.assertEqual(ler(pasta / "sessao.json").exercicios, ["desenhar_degraus"])

    def test_tempo_limita_a_prova_e_troca_fica_no_treino(self):
        pasta, sessao = criar(self.pasta, "Exame final", ["linha_de_onda"], pontos=6, minutos=480)
        _, entrega = preparar(pasta, BANCO["linha_de_onda"])
        (entrega / "linha_de_onda.c").write_text("int main(void) { return 0; }")
        output = self.terminal("exam\nexemm\n4\n1\ngrademe\ngrademe\ngrademe\nfinish\ns\n4\n0\n")
        self.assertNotIn("Três erros seguidos", output)
        self.assertIn("Exame final | Encerrada", output)
        self.assertIn("Não há sessões ativas para retomar", output)
        self.assertFalse((pasta / "sessao.json").exists())
        self.assertTrue((entrega / "linha_de_onda.c").exists())

    def test_menu_abre_a_final_cronometrada(self):
        output = self.terminal("exam\nexemm\n3\n2\ns\nstatus\nexit\n0\n")
        self.assertIn("Exame final", output)
        self.assertIn("Concluídos  0/17", output)
        pasta = next((self.pasta / "sessoes").iterdir())
        sessao = ler(pasta / "sessao.json")
        self.assertEqual(sessao.prazo - sessao.inicio, 8 * 3600)

    def test_especificacao_de_cabecalho_e_entrada_padrao(self):
        ex = BANCO["quadrante_ponto"]
        pasta, _ = criar(self.pasta, "C08", [ex.nome])
        subjects, entrega = preparar(pasta, ex)
        self.assertEqual((subjects / "ponto.h").read_text(), (entrega / "ponto.h").read_text())
        (entrega / ex.arquivo).write_text(
            '#include "ponto.h"\nint quadrante_ponto(struct s_ponto p) {'
            ' if (!p.x || !p.y) return 0; if (p.y > 0) return p.x > 0 ? 1 : 2;'
            ' return p.x < 0 ? 3 : 4; }'
        )
        self.assertTrue(corrigir(ex, entrega).passou)
        stdin = BANCO["contar_linhas_stdin"]
        (entrega / stdin.arquivo).write_text("int main(void) { return 0; }")
        resultado = corrigir(stdin, entrega)
        self.assertFalse(resultado.passou)
        self.assertIn(r'Entrada padrão  "a\nb\nc"', resultado.detalhe)
        (entrega / stdin.arquivo).write_text(
            '#include <unistd.h>\n#include <stdio.h>\nint main(void) { char c;'
            ' int n = 0; while (read(0, &c, 1) == 1) n += c == 10;'
            ' printf("%d\\n", n); }'
        )
        self.assertTrue(corrigir(stdin, entrega).passou)


if __name__ == "__main__":
    unittest.main()
