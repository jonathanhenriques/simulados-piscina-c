"""Regressões de correção, persistência e uso pelo terminal."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from piscina.__main__ import sortear_temas
from piscina.catalogo import (
    BANCO, ESTUDO, EXAMES, GRUPOS_TERMINAL, MODULOS,
    PERFIS, PROVA_LOCAL, TREINO_LIVRE, grupos_do_perfil,
)
from piscina.corretor import SEPARADOR_TEXTO, corrigir
from piscina.entrega_git import corrigir_enviado, executar_git, iniciar_git
from piscina.exercicios_linux import BANCO_LINUX, DIFICULDADES_LINUX, NIVEIS, ORDEM_PRATICA, TEMAS
from piscina.idioma import idioma
from piscina.sessao import caminho_enunciado, criar, preparar, sortear
from piscina.solucoes import arquivos_esperados, copiar_solucao, obter_solucao, tem_solucao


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

    def terminal(self, comandos, *args):
        return subprocess.run(
            [sys.executable, "-B", "-c",
             "from piscina import __main__ as cli; cli.ESPERA_CORRECAO = 0; cli.main()",
             "--workspace", str(self.pasta), *args],
            input=comandos, capture_output=True, text=True, timeout=10, check=True,
        ).stdout

    def test_catalogo_e_sorteio(self):
        self.assertEqual(len(MODULOS), 14)
        self.assertTrue(all(len(exercicios) >= 2 for _, exercicios in MODULOS.values()))
        self.assertEqual({n for _, nomes in MODULOS.values() for n in nomes}, set(ESTUDO))
        self.assertEqual(set(BANCO), set(ESTUDO) | set(EXAMES))
        self.assertEqual({n for perfil in PERFIS for grupo in grupos_do_perfil(perfil) for n in grupo}, set(EXAMES))
        self.assertEqual(PROVA_LOCAL[1], 300)
        self.assertEqual(len(grupos_do_perfil(PROVA_LOCAL)), 10)
        for perfil in (*PERFIS, PROVA_LOCAL):
            pontos = perfil[2]
            grupos = grupos_do_perfil(perfil)
            niveis = len(grupos)
            for _ in range(25):
                ordem = sortear(perfil)
                self.assertEqual(len(set(ordem)), niveis)
                self.assertTrue(all(n in grupos[i] for i, n in enumerate(ordem)))
            self.assertGreaterEqual(niveis * pontos, 100)
        grupos = grupos_do_perfil(PROVA_LOCAL)
        self.assertEqual(len(grupos) * PROVA_LOCAL[2], 100)
        self.assertEqual(set(NIVEIS), set(BANCO_LINUX))
        self.assertEqual(sum(len(grupo.split()) for grupo in GRUPOS_TERMINAL), len(BANCO_LINUX))
        distribuicoes = (
            (PROVA_LOCAL, ["Fácil"] * 3 + ["Médio"] * 4 + ["Avançado"] * 3),
            (TREINO_LIVRE, ["Fácil"] * 5 + ["Médio"] * 4 + ["Avançado"]),
        )
        for perfil, distribuicao in distribuicoes:
            for _ in range(25):
                sorteados = sortear(perfil)
                self.assertEqual(len(set(sorteados)), 10)
                self.assertEqual([DIFICULDADES_LINUX[nome] for nome in sorteados], distribuicao)
        self.assertEqual(ORDEM_PRATICA["C00"][:5], (
            "ft_putchar", "ft_print_alphabet", "ft_print_reverse_alphabet",
            "ft_print_numbers", "ft_is_negative",
        ))
        self.assertEqual(ORDEM_PRATICA["C08"][:6], (
            "ft.h", "ft_boolean.h", "ft_abs.h", "ft_point.h",
            "ft_strs_to_tab", "ft_show_tab",
        ))

    def test_abre_exame_e_cria_pastas_diretamente_na_raiz(self):
        output = self.terminal("1\n\n")
        self.assertIn("Comandos da prova", output)
        self.assertIn("Nível 0", output)
        self.assertNotIn("Escolha uma opção", output)
        self.assertIn("Exercícios concluídos  0/10", output)
        self.assertIn("A prova tem 5 horas e 10 exercícios sorteados.", output)
        self.assertIn("Restam 5 h 00 min 00 s.", output)
        self.assertTrue(output.rstrip().endswith("Mergulho C · Criado com  ❤️  por Jonathan"))
        abertura = output[:output.index("Pressione Enter para começar.")]
        self.assertNotIn("editor", abertura)
        self.assertNotIn("Criado com", abertura)
        pasta, = self.pasta.glob("p[0-9]*")
        self.assertRegex(pasta.name, r"^p01$")
        enunciado, = (pasta / "subjects").glob("*/subject.*.txt")
        primeiro = grupos_do_perfil(PROVA_LOCAL)[0]
        self.assertIn(enunciado.parent.name, primeiro)
        self.assertTrue(enunciado.is_file())
        self.assertEqual(enunciado.name, f"subject.{enunciado.parent.name}.txt")
        self.assertNotIn("Expected files", output)
        self.assertIn("Expected files   :", enunciado.read_text())
        self.assertIn(f"0: {enunciado.parent.name} por 10 pontos possíveis (Atual)", output)
        self.assertIn(
            "\n    Comandos\n    status: Progresso e tempo / grademe: Submeter exercício\n"
            "    finish: Encerrar / solucao: Resposta do exercício\n"
            "    trabalhar: Novo terminal", output,
        )
        self.assertIn("Resultado de cada correção, com os detalhes do acerto ou da falha.", output)
        rendu = pasta / "rendu"
        self.assertEqual([arq.name for arq in rendu.iterdir()], [".git"])
        self.assertIn(b"main", executar_git(rendu, "status").stdout)
        self.assertTrue((pasta / ".entregas.git").is_dir())
        passos = ("git add .", 'git commit -m "Entrega do exercício"', "git status", "git ls-files", "git push")
        indices = [output.index(f"\n      {passo}\n") for passo in passos]
        self.assertEqual(indices, sorted(indices))
        self.assertFalse((pasta / ".sessao.json").exists())

    def test_treino_abre_sem_menu_e_registra_falha_e_trace(self):
        conteudo = "\ngrademe\nn\ngrademe\ns\n\nstatus\nfinish\ns\n"
        output = self.terminal(conteudo, "--treino", "linha_de_onda")
        pasta, = self.pasta.glob("t[0-9]*")
        self.assertIn("Treino de C · Em andamento", output)
        self.assertNotIn("Tempo restante", output)
        self.assertIn("Tempo decorrido", output)
        self.assertNotIn("Nota", output)
        self.assertEqual(output.count("Aguarde a conclusão da correção"), 1)
        self.assertNotIn("Certo.", output)
        falha = output.index("\n    >>> Falha <<<\n")
        self.assertIn("Pressione Enter para continuar", output[falha:])
        self.assertIn("0: wave_line (Falha)", output[falha:])
        self.assertIn("1: wave_line (Atual)", output[falha:])
        self.assertNotIn("Nenhuma entrega enviada pelo Git", output)
        self.assertIn("Treino de C · Encerrada", output)
        self.assertIn("Resumo do desempenho", output)
        self.assertIn("Modo escolhido  Treino de C", output)
        self.assertIn("Tempo utilizado", output)
        self.assertIn("Nível 0: wave_line · Pendente · Falhas 1", output)
        trace, = (pasta / "traces").iterdir()
        self.assertEqual(trace.name, "0-0_wave_line.trace")
        self.assertIn("Nenhuma entrega enviada pelo Git", trace.read_text())
        self.assertIn(f"\n{SEPARADOR_TEXTO}\n", trace.read_text())

    def test_nova_execucao_abre_outra_pasta_sem_retoma(self):
        self.terminal("1\n\n")
        arquivo = self.pasta / ".ultimos-sorteios.json"
        primeira = json.loads(arquivo.read_text())[PROVA_LOCAL[0]]
        output = self.terminal("1\n\nfinish\ns\n")
        segunda = json.loads(arquivo.read_text())[PROVA_LOCAL[0]]
        self.assertTrue(set(primeira).isdisjoint(segunda))
        self.assertEqual(len(segunda), 10)
        self.assertNotIn("retomar", output.lower())
        provas = sorted(self.pasta.glob("p[0-9]*"))
        self.assertEqual(len(provas), 2)
        self.assertEqual(provas[1].name, provas[0].name[:-1] + "2")

    def test_treino_sem_tema_sorteia_dez_e_menu_tem_dois_modos(self):
        output = self.terminal("2\n1\n\nfinish\ns\n")
        self.assertIn("1. Exame", output)
        self.assertIn("2. Treino", output)
        self.assertNotIn("Prova final", output)
        self.assertIn("Exercícios resolvidos  0/10", output)
        candidatos = grupos_do_perfil(TREINO_LIVRE)[0]
        enunciado, = self.pasta.glob("t01/subjects/*/subject.*.txt")
        self.assertIn(enunciado.parent.name, candidatos)
        sorteios = self.pasta / ".ultimos-sorteios.json"
        primeiro = json.loads(sorteios.read_text())[TREINO_LIVRE[0]]
        self.terminal("2\n1\n\nfinish\ns\n")
        segundo = json.loads(sorteios.read_text())[TREINO_LIVRE[0]]
        self.assertNotEqual(primeiro[0], segundo[0])
        self.assertEqual(len(set(segundo)), 10)
        for nome, grupo in zip(segundo, grupos_do_perfil(TREINO_LIVRE), strict=True):
            self.assertIn(nome, grupo)

    def test_enunciado_distingue_programa_e_funcao(self):
        pasta, _ = criar(self.pasta, "Treino de C", ["wave_line", "clamp_value"])
        programa = BANCO_LINUX["wave_line"]
        funcao = BANCO_LINUX["clamp_value"]
        preparar(pasta, programa)
        preparar(pasta, funcao)
        texto = caminho_enunciado(pasta, programa).read_text()
        self.assertIn("Assignment name  : wave_line", texto)
        self.assertIn("Expected files   : wave_line.c", texto)
        self.assertIn("Allowed functions: write", texto)
        self.assertIn("Entrega de programa. Inclua main.", texto)
        self.assertNotIn("declarada da seguinte forma", texto)
        self.assertIn("$> ./wave_line | cat -e\n~.~.~$", texto)

        texto = caminho_enunciado(pasta, funcao).read_text()
        self.assertIn(f"{funcao.prototipo};", texto)
        self.assertIn("Entrega de função. Não inclua main.", texto)
        self.assertIn("cc -Wall -Wextra -Werror -c clamp_value.c", texto)

    def test_git_corrige_ultima_versao_enviada(self):
        pasta, _ = criar(self.pasta, "Treino de C", ["wave_line"])
        exercicio = BANCO_LINUX["wave_line"]
        _, entrega = preparar(pasta, exercicio)
        remoto = iniciar_git(pasta)
        self.assertFalse(corrigir_enviado(remoto, exercicio, entrega).passou)
        entrega.mkdir()
        codigo = entrega / exercicio.arquivo
        codigo.write_text("int main(void) { int arr; return 0; }")
        (entrega / "a.out").touch()
        rendu = entrega.parent
        executar_git(entrega, "add", ".")
        executar_git(rendu, "-c", "commit.gpgSign=false", "commit", "-m", "Primeira entrega")
        self.assertIn(b"main", executar_git(rendu, "status").stdout)
        self.assertIn(b"wave_line/wave_line.c", executar_git(rendu, "ls-files").stdout)
        self.assertIn(b"a.out", executar_git(rendu, "ls-files").stdout)
        executar_git(entrega, "rm", "--cached", "--", "a.out")
        self.assertTrue((entrega / "a.out").is_file())
        self.assertNotIn(b"a.out", executar_git(rendu, "ls-files").stdout)
        executar_git(rendu, "-c", "commit.gpgSign=false", "commit", "-m", "Retira binário")
        executar_git(entrega, "push")
        erro = corrigir_enviado(remoto, exercicio, entrega)
        self.assertIn(str(codigo), erro.detalhe)
        self.assertIn("unused variable", erro.detalhe)
        self.assertIn("-Werror", erro.detalhe)

        codigo.write_text('#include <unistd.h>\nint main(void) { write(1, "~.~.~\\n", 6); }')
        executar_git(entrega, "add", ".")
        executar_git(rendu, "-c", "commit.gpgSign=false", "commit", "-m", "Corrige a entrega")
        pendente = corrigir_enviado(remoto, exercicio, entrega)
        self.assertFalse(pendente.passou)
        self.assertIn("Dicas", pendente.texto())
        self.assertIn("difere do commit enviado", pendente.texto())
        executar_git(rendu, "push")
        self.assertTrue(corrigir_enviado(remoto, exercicio, entrega).passou)

    def test_temas_cobrem_variacoes_e_escolha_de_ponteiros(self):
        self.assertEqual(len(TEMAS), 15)
        output = self.terminal("2\n2\n\nfinish\ns\n", "--treino")
        self.assertIn("Como você quer treinar?", output)
        self.assertIn("Exercícios resolvidos  0/4", output)
        self.assertIn("Modo escolhido  Treino · C01 · Ponteiros e valores", output)
        enunciado, = self.pasta.glob("t01/subjects/*/subject.*.txt")
        self.assertIn(enunciado.parent.name, TEMAS["c01"][1])
        saida_dif = self.terminal("3\n3\n\nfinish\ns\n", "--treino")
        self.assertIn("Modo escolhido  Treino · Avançado", saida_dif)
        enunciado_dif, = self.pasta.glob("t02/subjects/*/subject.*.txt")
        self.assertEqual(DIFICULDADES_LINUX[enunciado_dif.parent.name], "Avançado")

    def test_treino_multitema_respeita_limite_e_ordena_por_dificuldade(self):
        output = self.terminal("2\n2\n1,2,3,4,5,6\n18\n1, 4, 6\n\nfinish\ns\n")
        self.assertIn("Escolha até 5 temas diferentes por sessão.", output)
        self.assertIn("Use apenas números da lista, separados por vírgulas.", output)
        self.assertIn("Exercícios resolvidos  0/6", output)
        self.assertIn("Temas escolhidos  C00 · Saída e laços, C03 · Comparação e junção, C05 · Laços e recursão", output)
        temas = list(TEMAS.values())[:5]
        sorteados = sortear_temas(temas)
        self.assertEqual(len(set(sorteados)), 10)
        self.assertEqual([NIVEIS[nome] for nome in sorteados], sorted(NIVEIS[nome] for nome in sorteados))
        for _, pool in temas:
            self.assertEqual(len(set(sorteados).intersection(pool)), 2)
        for codigo, tema in TEMAS.items():
            esperado = min(4, len(tema[1]))
            self.assertEqual(len(set(sortear_temas([tema]))), esperado, codigo)

    def test_solucoes_cobrem_banco(self):
        self.assertTrue(all(tem_solucao(exercicio) for exercicio in BANCO_LINUX.values()))
        pasta, _ = criar(self.pasta, "Treino de C", ["wave_line"])
        amostra = (
            "ft_strlen", "ft_swap", "first_word",
            "ft_range", "count_with_filter", "sign_panel", "ft_abs.h", "ft_strs_to_tab",
        )
        for nome in amostra:
            with self.subTest(exercicio=nome):
                exercicio = BANCO_LINUX[nome]
                arquivo = copiar_solucao(pasta, exercicio)
                resultado = corrigir(exercicio, arquivo.parent)
                self.assertTrue(resultado.passou, resultado.texto())

    def test_terminal_mostra_e_salva_todos_os_arquivos_da_solucao(self):
        for numero, nome in enumerate(("wave_line", "sign_panel"), 1):
            with self.subTest(exercicio=nome):
                exercicio = BANCO_LINUX[nome]
                saida = self.terminal("\nsolução\n\nfinish\ns\n", "--treino", nome)
                visualizacao = saida.split(f"Solução de {exercicio.nome}\n", 1)[1]
                codigo, depois = visualizacao.split("Pressione Enter para voltar.", 1)
                pasta = self.pasta / f"t{numero:02}" / "solucoes" / exercicio.nome
                fontes = obter_solucao(exercicio)
                for arquivo in arquivos_esperados(exercicio):
                    fonte = fontes[arquivo]
                    self.assertIn(f"    {arquivo}\n\n{fonte}", codigo)
                    self.assertEqual((pasta / arquivo).read_text(encoding="utf-8"), fonte)
                self.assertIn("Exercícios resolvidos  0/1", depois)

    def test_trabalhar_abre_na_entrega_e_preserva_path(self):
        self.pasta = self.pasta / "Com espaços"
        self.pasta.mkdir()
        binarios = self.pasta / "ferramentas"
        binarios.mkdir()
        registro = self.pasta / "terminal.txt"
        (binarios / "bash").write_text(
            '#!/bin/sh\nprintf "%s\\n" "$PWD" "$PATH" >> "$REGISTRO_TESTE"\n'
        )
        (binarios / "gnome-terminal").write_text(
            '#!/bin/sh\n[ "$1" = --window ] && [ "$2" = -- ] || exit 1\nshift 2\ncd /\nexec "$@"\n'
        )
        for arquivo in binarios.iterdir():
            arquivo.chmod(0o755)
        caminho = f"{binarios}:{os.environ.get('PATH', os.defpath)}"
        with patch.dict(os.environ, {"DISPLAY": "teste", "PATH": caminho, "REGISTRO_TESTE": str(registro)}):
            saida = self.terminal("\ntrabalhar\ntrabalhar\nfinish\ns\n", "--treino", "linha_de_onda")
        rendu = str(self.pasta / "t01" / "rendu")
        self.assertEqual(registro.read_text().splitlines(), [rendu, caminho, rendu, caminho])
        self.assertEqual(saida.count("Terminal de trabalho aberto em"), 2)
        self.assertIn("Exercícios resolvidos  0/1", saida)

    def test_trabalhar_exibe_comando_manual_sem_ambiente_grafico(self):
        with patch.dict(os.environ, {"DISPLAY": "", "WAYLAND_DISPLAY": ""}):
            saida = self.terminal("\ntrabalhar\nfinish\ns\n", "--treino", "linha_de_onda")
        self.assertIn("A abertura automática falhou.", saida)
        for nome in ("rendu", "subjects", "traces"):
            self.assertIn(f"cd {self.pasta / 't01' / nome}", saida)
        self.assertIn("Exercícios resolvidos  0/1", saida)

    def test_especificacao_de_cabecalho_e_entrada_padrao(self):
        ex = BANCO["quadrante_ponto"]
        pasta, _ = criar(self.pasta, "C08", [ex.nome])
        subjects, entrega = preparar(pasta, ex)
        self.assertTrue((subjects / "ponto.h").is_file())
        self.assertFalse(entrega.exists())
        entrega.mkdir()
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
