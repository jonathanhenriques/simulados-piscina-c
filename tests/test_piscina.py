"""Regressões de correção, persistência e uso pelo terminal."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from piscina.listas42 import ENTREGAS_42, LISTAS_42
from piscina.__main__ import jogar, mostrar_status, normalizar_recorte, revisar, sortear_temas
from piscina.catalogo import (
    BANCO, GRUPOS_TERMINAL, PROVA_LOCAL, PROVA_POR_DIFICULDADE, PROVA_VARIADOS, RECORTES_PROVA, TREINO_LIVRE, grupos_do_perfil,
)
from piscina.corretor import SEPARADOR_TEXTO, Resultado, corrigir
from piscina.entrega_git import corrigir_enviado, executar_git, iniciar_git
from piscina.exportar_web import exportar
from piscina.exercicios_linux import (
    BANCO_LINUX, DIFICULDADES_LINUX, EXERCICIOS_POR_TITULO, NIVEIS, ORDEM_PRATICA, TEMAS,
    filtrar_treino, resolver_exercicio_linux,
)
from piscina.idioma import idioma
from piscina.novos_desafios import DESAFIOS_NOVOS, EXTRAS_NOVOS, NOVOS_POR_TEMA
from piscina.titulos import nome_exibido, titulo_exercicio
from piscina.sessao import caminho_enunciado, criar, preparar, sortear, sortear_prova
from piscina.unificado import DIFICULDADES_UNIFICADAS, MODELOS
from piscina.provas42 import NIVEIS_EXAME
from piscina.solucoes import arquivos_esperados, copiar_solucao, obter_solucao, tem_solucao
from piscina.variacoes import VARIACOES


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
        self.assertIn("Primeira diferença", resultado.texto(com_dicas=False))
        self.assertNotIn("Falta apenas a quebra de linha final", resultado.texto(com_dicas=False))
        self.assertIn("Falta apenas a quebra de linha final", resultado.texto())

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
        gabarito = obter_solucao(BANCO_LINUX["even_report"])
        (self.pasta / "main.c").write_text(gabarito["main.c"])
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
        self.assertEqual(len(ORDEM_PRATICA), 15)
        self.assertEqual(len(DESAFIOS_NOVOS), 121)
        self.assertEqual(len(BANCO_LINUX), 464)
        self.assertEqual(set(EXERCICIOS_POR_TITULO.values()), set(BANCO_LINUX))
        novos_por_tema = [10, 12, 20, 8, 5, 8, 5, 11, 11, 5, 8, 5, 5, 8]
        for i, quantidade in enumerate(novos_por_tema):
            tema = f"C{i:02d}"
            self.assertEqual(len(NOVOS_POR_TEMA[tema]) + len(EXTRAS_NOVOS[tema]), quantidade)
        self.assertEqual(PROVA_LOCAL[1], 300)
        self.assertEqual(set(NIVEIS), set(BANCO_LINUX))
        self.assertEqual(sum(len(grupo.split()) for grupo in GRUPOS_TERMINAL), len(BANCO_LINUX))
        for _ in range(25):
            sorteados = sortear(TREINO_LIVRE)
            self.assertEqual(len(set(sorteados)), 10)
            niveis = [DIFICULDADES_LINUX[nome] for nome in sorteados]
            self.assertEqual(niveis[:5], ["Fácil"] * 5)
            self.assertEqual(niveis[5:], ["Médio"] * 4 + ["Difícil"])
        self.assertIn("draw_meter", ORDEM_PRATICA["C00"])
        self.assertIn("sensor_band.h", ORDEM_PRATICA["C11"])
        self.assertEqual({p.parent.name for p in Path("piscina/gabaritos").glob("*/*")},
                         {nome for grupo in ORDEM_PRATICA.values() for nome in grupo})

    def test_listas_da_42_no_treino(self):
        self.assertEqual([len(lista.ordem) for lista in LISTAS_42], [9, 9, 13, 6, 6, 9, 4, 6, 6])
        self.assertEqual(ENTREGAS_42["ft_split"], ["C07/ex05"])
        self.assertNotIn("ft_list_push_front", BANCO_LINUX)
        self.assertIn("sensor_band.h", BANCO_LINUX)
        self.assertEqual(titulo_exercicio("ft_ten_queens_puzzle"), "The Ten Queens")
        self.terminal("", "--lista", "C04")
        conteudo = next(self.pasta.glob("t*/subjects/ft_strlen/subject.ft_strlen.txt")).read_text()
        self.assertIn("Nome do exercício: ft_strlen", conteudo)
        self.assertIn("C04/ex00", conteudo)

    def test_exercicios_por_nivel_de_exame(self):
        self.assertIn("ft_strlen", NIVEIS_EXAME["1"])
        self.assertIn("ft_atoi_exam", NIVEIS_EXAME["2"])
        self.assertIn("count_words", NIVEIS_EXAME["relatos"])
        self.assertEqual(BANCO_LINUX["ft_atoi_exam"].arquivo, "ft_atoi.c")
        self.assertEqual(resolver_exercicio_linux("ft_atoi (Exam)"), "ft_atoi_exam")
        saida = self.terminal("", "--nivel-exame", "2")
        self.assertIn("Estilo de exame · Nível 2", saida)
        self.assertIn("alpha_mirror", saida)

    def test_modelos_e_assuntos_de_entrada(self):
        self.assertEqual([len(grupo) for _, grupo in MODELOS], [18, 18, 26, 12, 12, 18, 8, 12, 12])
        titulo, nomes = filtrar_treino("C00")
        self.assertIn("Modelo lista C00", titulo)
        self.assertEqual(nomes[:3], ["show_char", "show_alphabet", "show_reverse_alphabet"])
        for prefixo in ("ponteiros", "listas"):
            for numero in (1, 2):
                _, nomes = filtrar_treino(assunto=f"{prefixo}-{numero}")
                self.assertTrue(nomes)
                self.assertEqual({DIFICULDADES_UNIFICADAS[nome] for nome in nomes}, {"easy"})

    def test_abre_exame_e_cria_pastas_diretamente_na_raiz(self):
        output = self.terminal("1\n")
        self.assertIn("10 exercícios · 5 horas · 10 pontos por acerto", output)
        self.assertNotIn("exercícios fáceis", output)
        self.assertNotIn("Conteúdo da prova >>>", output)
        self.assertNotIn("Pressione Enter para começar.", output)
        self.assertIn("Conteúdo da prova  Catálogo completo", output)
        self.assertIn("Exercícios resolvidos  0/10", output)
        self.assertIn("Sua nota atual é 0/100.", output)
        self.assertIn("A prova termina em", output)
        self.assertIn("Restam 5 h 00 min 00 s.", output)
        self.assertTrue(output.rstrip().endswith("Mergulho C · Criado com  ❤️  por Jonathan"))
        self.assertTrue(output.endswith("Jonathan\n\n\n\n"))
        abertura = output[:output.index("Mergulho C · Exame")]
        self.assertNotIn("editor", abertura)
        self.assertNotIn("Criado com", abertura)
        pasta, = self.pasta.glob("p[0-9]*")
        self.assertRegex(pasta.name, r"^p01$")
        enunciado, = (pasta / "subjects").glob("*/subject.*.txt")
        self.assertEqual(DIFICULDADES_UNIFICADAS[enunciado.parent.name], "easy")
        self.assertTrue(enunciado.is_file())
        self.assertEqual(enunciado.name, f"subject.{enunciado.parent.name}.txt")
        self.assertNotIn("Arquivos da entrega", output)
        self.assertIn("Arquivos esperados:", enunciado.read_text())
        self.assertIn(f"Exercício atual  {nome_exibido(enunciado.parent.name)}", output)
        self.assertNotIn("pular    Avançar com falha", output)
        self.assertNotIn("Pulados", output)
        self.assertIn("Abrir novo terminal", output)
        self.assertIn("subject  Enunciados e anexos", output)
        self.assertIn("rendu    Repositório de entrega", output)
        self.assertIn("trace    Resultados das correções", output)
        self.assertIn(f"Enunciado  {enunciado}", output)
        self.assertIn(f"Entrega    {pasta / 'rendu' / enunciado.parent.name}/", output)
        self.assertIn(f"Correções  {pasta / 'traces'}/", output)
        self.assertNotIn("\n      git push\n", output)
        self.assertLess(output.index("Restam"), output.index("Comandos"))
        self.assertLess(output.index("Comandos"), output.index("mergulho>"))
        rendu = pasta / "rendu"
        self.assertEqual([arq.name for arq in rendu.iterdir()], [".git"])
        self.assertIn(b"main", executar_git(rendu, "status").stdout)
        self.assertTrue((pasta / ".entregas.git").is_dir())
        self.assertFalse((pasta / ".sessao.json").exists())

    def test_treino_abre_sem_menu_e_registra_falha_e_trace(self):
        conteudo = "\ngrademe\nn\ngrademe\ns\n\nstatus\nfinish\ns\n"
        output = self.terminal(conteudo, "--treino", "linha_de_onda")
        pasta, = self.pasta.glob("t[0-9]*")
        self.assertIn("Mergulho C · Treino", output)
        self.assertNotIn("Tempo restante", output)
        self.assertIn("Tempo decorrido", output)
        self.assertNotIn("Nota", output)
        self.assertEqual(output.count("Corrigindo a entrega"), 1)
        abertura, _, confirmacao = output.partition("Antes de continuar")
        self.assertNotIn("\n      git push\n", abertura)
        passos = ("git status", "git add -- wave_line/", 'git commit -m "Entrega do exercício"',
                  "git status", "git ls-files -- wave_line/", "git push")
        indices = []
        for passo in passos:
            indices.append(confirmacao.index(f"\n      {passo}\n", indices[-1] + 1 if indices else 0))
        self.assertEqual(indices, sorted(indices))
        self.assertLess(indices[-1], confirmacao.index("Tem certeza? [s/y/N]"))
        falha = output.index("\n    >>> Falha <<<\n")
        self.assertIn("Aperte Enter para continuar", output[falha:])
        self.assertIn("0. wave_line · Falha", output[falha:])
        self.assertNotIn("Nenhuma entrega enviada pelo Git", output)
        self.assertIn("Treino de C · Encerrada", output)
        self.assertIn("Tempo utilizado", output)
        self.assertIn("1. wave_line · Pendente · Falhas 1", output)
        trace, = (pasta / "traces").iterdir()
        self.assertEqual(trace.name, "0-0_wave_line.trace")
        self.assertIn("Nenhuma entrega enviada pelo Git", trace.read_text())
        self.assertIn(f"\n{SEPARADOR_TEXTO}\n", trace.read_text())

    def test_historico_do_exame_agrupa_tentativas_por_nivel(self):
        pasta, sessao = criar(self.pasta, "Prova de C", ["show_char", "set_to_ten"], pontos=10, minutos=300)
        sessao.registrar_tentativa()
        sessao.registrar_tentativa(passou=True)
        with redirect_stdout(StringIO()) as saida:
            mostrar_status(pasta, sessao, BANCO_LINUX["set_to_ten"])
        texto = saida.getvalue()
        esperado = (
            "Você está no nível 1.", "Sua nota atual é 10/100.", "Nível 0",
            "0. show_char · 10 pontos possíveis · Falha", "1. show_char · 10 pontos obtidos · Sucesso",
            "Nível 1", "0. set_to_ten · 10 pontos possíveis · Atual", "Exercício atual  set_to_ten",
            f"Entrega    {pasta / 'rendu' / 'set_to_ten'}/", "A prova termina em", "Comandos",
        )
        posicoes = [texto.index(trecho) for trecho in esperado]
        self.assertEqual(posicoes, sorted(posicoes))

    def test_exame_recusa_pular_sem_avancar_nem_registrar_falha(self):
        output = self.terminal("1\npular\nstatus\nfinish\ns\n")
        self.assertIn("No exame, resolva o exercício atual para avançar.", output)
        self.assertNotIn("Pular e registrar uma falha?", output)
        self.assertNotIn("Você está no nível 1.", output)
        self.assertIn("Nota final  0/100", output)
        self.assertIn("Tentativas  0 · Falhas  0", output)
        self.assertFalse(list(self.pasta.glob("p01/traces/*.trace")))

    def test_pular_no_treino_registra_falha_e_avanca(self):
        output = self.terminal("pular\nn\npular\ny\nfinish\ns\n", "--treino", "C01")
        self.assertIn("pular    Avançar com falha", output)
        self.assertIn("Você está no nível 1.", output)
        self.assertIn("Exercício atual  set_through_two", output)
        self.assertIn("Tentativas  1 · Falhas  1", output)
        self.assertIn("1. set_to_ten · Pulado · Falhas 1", output)
        trace, = self.pasta.glob("t01/traces/*.trace")
        self.assertEqual(trace.name, "0-0_set_to_ten.trace")
        self.assertIn("$> pular", trace.read_text())
        self.assertIn("vale zero pontos", trace.read_text())

        treino = self.terminal("pular\ns\n", "--treino", "show_char")
        self.assertIn("Treino de C · Concluída", treino)
        self.assertIn("Exercícios resolvidos  0/1  ·  Pulados  1", treino)

    def test_nova_execucao_abre_outra_pasta_sem_retoma(self):
        self.terminal("\n", "--exame", "todos")
        arquivo = self.pasta / ".ultimos-sorteios.json"
        primeira = json.loads(arquivo.read_text())[PROVA_LOCAL[0]]
        output = self.terminal("1\nfinish\ns\n")
        segunda = json.loads(arquivo.read_text())[PROVA_LOCAL[0]]
        self.assertTrue(set(primeira).isdisjoint(segunda))
        self.assertEqual(len(segunda), 10)
        self.assertNotIn("retomar", output.lower())
        provas = sorted(self.pasta.glob("p[0-9]*"))
        self.assertEqual(len(provas), 2)
        self.assertEqual(provas[1].name, provas[0].name[:-1] + "2")

    def test_exame_respeita_recorte_e_progride_em_dificuldade(self):
        self.assertEqual(list(RECORTES_PROVA), [*(f"C{i:02}" for i in range(14)), "all"])
        for numero in range(14):
            codigo = f"C{numero:02}"
            self.assertEqual(normalizar_recorte(str(numero)), codigo)
            self.assertEqual(normalizar_recorte(codigo), codigo)
        self.assertEqual(normalizar_recorte("todos"), "all")
        self.assertEqual(normalizar_recorte("14"), PROVA_VARIADOS)
        self.assertEqual(normalizar_recorte("Variados"), PROVA_VARIADOS)
        for invalido in ("", "-1", "15"):
            self.assertIsNone(normalizar_recorte(invalido))
        rank = {nivel: i for i, nivel in enumerate(PROVA_POR_DIFICULDADE)}
        sequencia = [nivel for nivel, n in PROVA_POR_DIFICULDADE.items() for _ in range(n)]
        for recorte, (listas, extras) in RECORTES_PROVA.items():
            with self.subTest(recorte=recorte):
                for _ in range(15):
                    fila = sortear_prova(recorte)
                    self.assertEqual(len(set(fila)), 10)
                    if recorte == "all":
                        self.assertEqual([DIFICULDADES_UNIFICADAS[nome] for nome in fila], sequencia)
                        continue
                    self.assertEqual(sum(nome in listas for nome in fila), 7)
                    self.assertEqual(sum(nome in extras for nome in fila), 3)
                    dificuldades = [rank[DIFICULDADES_UNIFICADAS[nome]] for nome in fila]
                    self.assertEqual(dificuldades[:2], [0, 0])
                    self.assertEqual(dificuldades, sorted(dificuldades))
        listas, extras = RECORTES_PROVA["C03"]
        self.assertIn("sum_digits", listas)
        self.assertIn("short_label", extras)
        self.assertNotIn("copy_without_digits", extras)
        primeira = sortear_prova("C00")
        segunda = sortear_prova("C00", primeira)
        self.assertEqual(len(set(segunda)), 10)
        listas, extras = RECORTES_PROVA["C00"]
        inevitaveis = max(0, 2 * 7 - len(listas)) + max(0, 2 * 3 - len(extras))
        self.assertEqual(len(set(primeira) & set(segunda)), inevitaveis)

    def test_exame_fora_das_listas_usa_apenas_variados(self):
        output = self.terminal("\nfinish\ns\n", "--exame", "14")
        self.assertIn("Conteúdo da prova  Fora dos temas", output)
        arquivo = self.pasta / ".ultimos-sorteios.json"
        fila = json.loads(arquivo.read_text())[PROVA_LOCAL[0]]
        listas, extras = RECORTES_PROVA["all"]
        self.assertEqual(len(set(fila)), 10)
        self.assertTrue(set(fila).issubset(extras))
        self.assertTrue(set(fila).isdisjoint(listas))
        niveis = [DIFICULDADES_UNIFICADAS[nome] for nome in fila]
        self.assertEqual(niveis[:2], ["easy", "easy"])
        self.assertEqual(niveis, sorted(niveis, key=tuple(PROVA_POR_DIFICULDADE).index))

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
        self.assertTrue(texto.startswith("Nome do exercício: wave_line\nArquivos esperados: wave_line.c\nFunções permitidas: write\n\n"))
        self.assertIn("Entrega de programa. Inclua main.", texto)
        self.assertNotIn("declarada da seguinte forma", texto)
        self.assertIn("$ ./wave_line | cat -e\n~.~.~$", texto)

        texto = caminho_enunciado(pasta, funcao).read_text()
        self.assertIn(f"{funcao.prototipo};", texto)
        self.assertLess(texto.index("Funções permitidas:"), texto.index(funcao.pt))
        self.assertLess(texto.index(funcao.pt), texto.index(funcao.prototipo))
        self.assertLess(texto.index(funcao.prototipo), texto.index("Exemplos"))
        self.assertIn("Entrega de função. O corretor fornece a main de teste.", texto)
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
        output = self.terminal("finish\ns\n", "--treino", "1")
        self.assertNotIn("Escolher temas", output)
        self.assertIn("Exercícios resolvidos  0/4", output)
        self.assertIn("Treino · Texto no próprio vetor", output)
        enunciado, = self.pasta.glob("t01/subjects/*/subject.*.txt")
        self.assertIn(enunciado.parent.name, TEMAS["c01"][1])
        saida_dif = self.terminal("3\n3\n\nfinish\ns\n", "--treino")
        self.assertIn("3. Por dificuldade\n       Escolha entre fácil, médio e difícil.\n", saida_dif)
        self.assertIn("4. Listas da 42\n       Pratique C00 a C08 na ordem de entrega.", saida_dif)
        self.assertIn("5. Exercícios no estilo de exames", saida_dif)
        self.assertIn("1. Fácil\n    2. Médio\n    3. Difícil\n\n", saida_dif)
        self.assertIn("Treino · Difícil", saida_dif)
        enunciado_dif, = self.pasta.glob("t02/subjects/*/subject.*.txt")
        self.assertEqual(DIFICULDADES_LINUX[enunciado_dif.parent.name], "Difícil")

    def test_modelos_e_assuntos_omitem_pergunta_com_nivel_unico(self):
        output = self.terminal("2\n2\n0\n1\nfinish\ns\n")
        self.assertIn("2. Modelos e assuntos", output)
        self.assertRegex(output, r"Escolha > \n{8,}    Treino\n")
        self.assertRegex(output, r"Escolha > \n{8,}    Modelo de lista\n")
        self.assertIn("0. C00", output)
        self.assertIn("13. C13", output)
        self.assertIn("Digite um número de 0 a 13. Aperte Enter para todos.", output)
        self.assertIn("1. Declarar variáveis (básico)", output)
        self.assertNotIn("Dificuldade >", output)
        self.assertNotIn("Pressione Enter para começar.", output)
        self.assertIn("Exercício atual", output)
        self.assertIn("Treino · Modelo lista C00 · Declarar variáveis (básico)", output)

    def test_menu_mostra_apenas_os_grupos_numerados_de_ponteiros(self):
        output = self.terminal("2\n2\n1\n")
        self.assertIn(". Ponteiros 1", output)
        self.assertIn(". Ponteiros 2", output)
        self.assertNotRegex(output, r"\. Ponteiros(?: {2,}|\n)")
        saida_cli = self.terminal("finish\ns\n", "--assunto", "ponteiros")
        self.assertIn("Treino · Ponteiros", saida_cli)

    def test_sorteio_de_temas_ordena_por_dificuldade(self):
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
        for nome, exercicio in BANCO_LINUX.items():
            with self.subTest(exercicio=nome):
                arquivo = copiar_solucao(pasta, exercicio)
                resultado = corrigir(exercicio, arquivo.parent)
                self.assertTrue(resultado.passou, resultado.texto())

    def test_terminal_mostra_e_salva_todos_os_arquivos_da_solucao(self):
        for numero, nome in enumerate(("wave_line", "sign_panel"), 1):
            with self.subTest(exercicio=nome):
                exercicio = BANCO_LINUX[nome]
                saida = self.terminal("\nsolução\n\nfinish\ns\n", "--treino", nome)
                visualizacao = saida.split(f"Solução de {nome_exibido(exercicio.nome)}\n", 1)[1]
                codigo, depois = visualizacao.split("Pressione Enter para voltar.", 1)
                pasta = self.pasta / f"t{numero:02}" / "solucoes" / exercicio.nome
                fontes = obter_solucao(exercicio)
                for arquivo in arquivos_esperados(exercicio):
                    fonte = fontes[arquivo]
                    self.assertIn(f"    {arquivo}\n\n{fonte}", codigo)
                    self.assertEqual((pasta / arquivo).read_text(encoding="utf-8"), fonte)
                self.assertIn("Exercícios resolvidos  0/1", depois)

    def test_treino_aceita_titulo_e_preserva_arquivo_canonico(self):
        self.assertEqual(resolver_exercicio_linux("converter  horario em minutos"), "ticket_minutes")
        self.assertEqual(resolver_exercicio_linux("spot_marker"), "spot_marker")
        saida = self.terminal("\nfinish\ns\n", "--treino", "Buscar marcador")
        self.assertIn("Exercício atual  spot_marker", saida)
        subject, = self.pasta.glob("t01/subjects/spot_marker/subject.spot_marker.txt")
        self.assertIn("Arquivos esperados: spot_marker.c", subject.read_text())
        self.assertIn("cc -Wall -Wextra -Werror spot_marker.c", subject.read_text())

    def test_treino_busca_por_nome_e_preserva_variantes(self):
        saida = self.terminal("6\ncount wrods\n0\n", "--treino")
        self.assertIn("Resultados da busca", saida)
        self.assertIn("0. count_words", saida)
        self.assertIn("Exercícios resolvidos  0/1", saida)
        enunciado, = self.pasta.glob("t01/subjects/*/subject.*.txt")
        self.assertEqual(enunciado.parent.name, "count_words")

        variantes = self.terminal("6\nFT ATO\n1\n", "--treino")
        self.assertIn("0. ft_atoi · C04", variantes)
        self.assertIn("1. ft_atoi (Exam) · Estilo de exame · Nível 2", variantes)
        assunto, = self.pasta.glob("t02/subjects/*/subject.*.txt")
        self.assertEqual(assunto.parent.name, "ft_atoi_exam")

    def test_treino_busca_permite_refazer_e_escolher_ultimo_do_catalogo(self):
        ultimo = len(BANCO_LINUX) - 1
        saida = self.terminal(f"6\n\nvoltar\nxyz987654321\nvoltar\n6\n\n{ultimo}\n", "--treino")
        self.assertIn("Nenhum exercício encontrado.", saida)
        self.assertIn("0. add_decimal_strings", saida)
        self.assertIn(f"{ultimo}. write_with_alphabet", saida)
        enunciado, = self.pasta.glob("t01/subjects/*/subject.*.txt")
        self.assertEqual(enunciado.parent.name, "write_with_alphabet")

    def test_catalogo_volta_ao_menu_principal_ou_fecha_sem_criar_sessao(self):
        for comandos, aberturas in (("2\n6\n\nsair\n", 1), ("2\n6\n\nmenu\nsair\n", 2)):
            with self.subTest(comandos=comandos):
                saida = self.terminal(comandos)
                self.assertIn("voltar · Voltar à busca  |  menu · Menu principal  |  sair · Encerrar", saida)
                self.assertEqual(saida.count("1. Exame\n"), aberturas)
                self.assertIn("Simulador fechado.", saida)
                self.assertFalse(list(self.pasta.iterdir()))

    def test_voltar_nos_filtros_e_nos_outros_submenus(self):
        comandos = "2\n2\n\n\nvoltar\nvoltar\nvoltar\n3\nvoltar\n4\nvoltar\n5\nvoltar\nvoltar\nsair\n"
        saida = self.terminal(comandos)
        self.assertEqual(saida.count("Modelo de lista >"), 2)
        self.assertEqual(saida.count("Assunto >"), 2)
        self.assertEqual(saida.count("Listas da 42 >"), 1)
        self.assertEqual(saida.count("Estilo de exame por nível >"), 1)
        self.assertEqual(saida.count("1. Exame\n"), 2)
        self.assertFalse(list(self.pasta.iterdir()))

    def test_menu_e_sair_na_sessao_ativa_pedem_confirmacao(self):
        saida = self.terminal("menu\nn\nstatus\nmenu\ns\n2\n6\ncount_words\n0\nsair\ns\n",
                              "--treino", "spot_marker")
        self.assertEqual(saida.count("Encerrar o treino e voltar ao menu principal? [s/N]"), 2)
        self.assertIn("Encerrar o treino e fechar o simulador? [s/N]", saida)
        self.assertIn("Exercício atual  count_words", saida)
        self.assertIn("Simulador fechado.", saida)
        self.assertEqual(sorted(p.name for p in self.pasta.glob("t[0-9]*")), ["t01", "t02"])

    def test_dicas_progressivas_e_solucoes_depois_do_exame(self):
        treino = self.terminal("\ndica\n\ndica\n\nfinish\ns\n", "--treino", "clamp_value")
        self.assertLess(treino.index("Dica 1/2 |"), treino.index("Dica 2/2 |"))
        self.assertIn("Características do exercício", treino)
        subject, = (self.pasta / "t01" / "subjects").glob("*/subject.*.txt")
        self.assertIn("Funções permitidas: nenhuma", subject.read_text())

        exame = self.terminal("\ndica\nsolucao\nfinish\ns\n", "--exame", "0", "--solucoes")
        self.assertEqual(exame.count("Dicas e soluções ficam disponíveis na revisão"), 2)
        self.assertNotIn("Dica 1/2 |", exame)
        self.assertNotIn("Características do exercício", exame)
        self.assertNotIn("Solução de ", exame)
        self.assertLess(exame.index("Nota final"), exame.index("Soluções da revisão"))
        self.assertTrue(list((self.pasta / "p01" / "solucoes").glob("*/*.c")))

    def test_detalhes_longos_sao_distribuidos_nas_dicas_do_terminal(self):
        treino = self.terminal("\ndica\n\ndica\n\nfinish\ns\n", "--treino", "ft_atoi_base")
        primeira, segunda = treino.split("Dica 2/2 |", 1)
        self.assertIn("comprimento define a base", primeira)
        self.assertIn("overflow", segunda)
        self.assertNotIn("overflow", primeira)

    def test_catalogo_web_exibe_detalhes_de_cada_variante_nos_dois_idiomas(self):
        exercicios = exportar()["exercises"]
        for ex in exercicios.values():
            for idioma in ("pt", "en"):
                self.assertEqual(len(ex["hints"][idioma]), len(ex["hintDetails"][idioma]), ex["name"])
                self.assertTrue(ex["hintDetails"][idioma][0], ex["name"])
        for idioma, decimal, alfabeto, exame in (
            ("pt", "Base fixa 10", "comprimento define a base", "número de 2 a 16"),
            ("en", "Fixed base 10", "length gives the base", "number from 2 to 16"),
        ):
            for nome, trecho in (("ft_atoi", decimal), ("ft_atoi_base", alfabeto), ("ft_atoi_base_exam", exame)):
                self.assertIn(trecho, exercicios[nome]["hintDetails"][idioma][0][0])

    def test_variacoes_cobrem_o_catalogo_sem_entrar_no_sorteio_ou_no_menu(self):
        catalogo = exportar()
        self.assertEqual(set(BANCO_LINUX), set(VARIACOES))
        self.assertEqual(len(catalogo["variations"]), len(catalogo["exercises"]))
        for base, extra in VARIACOES.items():
            self.assertNotIn(extra.exercicio.nome, BANCO_LINUX)
            self.assertNotEqual(extra.exercicio.pt, BANCO_LINUX[base].pt)
            self.assertEqual(set(extra.solucoes), set(arquivos_esperados(extra.exercicio)))
            web = catalogo["variations"][extra.exercicio.nome]
            self.assertEqual(web["base"], base)
            self.assertEqual(web["examLevel"], None)
            self.assertTrue(web["cases"] and web["hints"]["pt"] and web["hints"]["en"])
        fila = {nome for escopo in catalogo["exam"]["scopes"] for nome in escopo["lists"]}
        self.assertTrue(fila.isdisjoint(catalogo["variations"]))

    def test_variacao_pulada_retorna_ao_proximo_sem_registrar_falha_no_percurso(self):
        pasta, sessao = criar(self.pasta, "Treino de C", ["ft_strlen", "ft_swap"])
        entradas = StringIO("grademe\ns\nvariacao\npular\ns\nfinish\ns\n")
        saida = StringIO()
        with (
            patch("sys.stdin", entradas), patch("piscina.__main__.ESPERA_CORRECAO", 0),
            patch("piscina.__main__.corrigir_enviado", return_value=Resultado(True, "Aprovado", "")),
            redirect_stdout(saida),
        ):
            jogar(pasta, sessao, remoto=None)
        tela = saida.getvalue()
        self.assertLess(tela.index("Praticar variação"), tela.index("Variação pulada"))
        self.assertLess(tela.index("Variação pulada"), tela.index("Exercício atual  ft_swap"))
        self.assertEqual(sessao.exercicios, ["ft_strlen", "ft_swap"])
        self.assertEqual((sessao.resolvidos, sessao.pulados), (1, 0))
        extra = VARIACOES["ft_strlen"].exercicio
        self.assertIn("tabulação", caminho_enunciado(pasta, extra).read_text())
        self.assertTrue(list((pasta / "traces").glob("*var_ft_strlen.trace")))

    def test_primeira_dica_apos_uma_falha_usa_o_diagnostico_do_exercicio(self):
        pasta, sessao = criar(self.pasta, "Treino de C", ["wave_line", "ft_swap"])
        entradas = StringIO("grademe\ns\ndica\n\ndica\n\nfinish\ns\n")
        saida = StringIO()
        resultado = Resultado(False, "Resultado diferente", "", dicas=("Falta apenas a quebra de linha final.",),
                              diff=('"~.~.~\\n"', '"~.~.~"'))
        with (
            patch("sys.stdin", entradas), patch("piscina.__main__.ESPERA_CORRECAO", 0),
            patch("piscina.__main__.corrigir_enviado", return_value=resultado), redirect_stdout(saida),
        ):
            jogar(pasta, sessao, remoto=None)
        tela = saida.getvalue()
        self.assertLess(tela.index("Dica sobre o erro |"), tela.index("Dica 1/2 |"))
        self.assertIn("Falta apenas a quebra de linha final.", tela)
        self.assertNotIn("Praticar variação", tela)

    def test_revisao_do_exame_separa_as_telas(self):
        exercicio = BANCO_LINUX["show_char"]
        saida = StringIO()
        entradas = "s\n1\ndica\nsolucao\ndica\n\n\n"
        with patch("sys.stdin", StringIO(entradas)), redirect_stdout(saida):
            revisar(self.pasta, [exercicio], {})

        tela = saida.getvalue()
        for prompt, titulo in (
            (r"Abrir a revisão do exame\? \[s/N\]", "Revisão do exame"),
            ("Exercício >", "Revisão de show_char"),
            ("Ação >", "Dicas de show_char"),
            ("Ação >", "Solução de show_char"),
            ("Ação >", "Revisão do exame"),
        ):
            self.assertRegex(tela, rf"{prompt} \n{{8,}}    {titulo}\n")
        self.assertLess(tela.index("Dica 1/2 |"), tela.index("Solução de show_char"))
        self.assertLess(tela.index("Solução de show_char"), tela.index("Dica 2/2 |"))
        self.assertTrue((self.pasta / "solucoes/show_char/show_char.c").is_file())

    def test_treino_oferece_revisao_dos_exercicios_alcancados(self):
        nomes = ["show_char", "clamp_value", "wave_line"]
        pasta, sessao = criar(self.pasta, "Treino de C", nomes)
        entradas = StringIO("pular\ns\nfinish\ns\ns\n1\nsolucao\n\n2\ndica\n\n\n")
        saida = StringIO()
        with (
            patch("sys.stdin", entradas), patch.object(entradas, "isatty", return_value=True),
            patch("piscina.__main__.terminal_interativo", return_value=True), redirect_stdout(saida),
        ):
            jogar(pasta, sessao, remoto=None)

        tela = saida.getvalue()
        resumo = tela.index("Tempo utilizado")
        convite = tela.index("Abrir a revisão do treino? [s/N]")
        self.assertLess(resumo, convite)
        lista = tela.split("Revisão do treino", 1)[1].split("Exercício >", 1)[0]
        for nome in nomes[:2]:
            self.assertIn(nome_exibido(nome), lista)
        self.assertNotIn(nome_exibido(nomes[2]), lista)
        self.assertIn("Exercício pulado.", tela[convite:])
        self.assertIn("Nenhuma entrega corrigida neste exercício.", tela[convite:])
        self.assertIn("Dica 1/", tela[convite:])
        self.assertTrue((pasta / "solucoes/show_char/show_char.c").is_file())

    def test_atalhos_abrem_as_tres_pastas_e_preservam_path(self):
        self.pasta = self.pasta / "Com espaços"
        self.pasta.mkdir()
        binarios = self.pasta / "ferramentas"
        binarios.mkdir()
        registro = self.pasta / "terminal.txt"
        (binarios / "bash").write_text(
            '#!/bin/sh\nprintf "%s\\n" "$PWD" "$PATH" >> "$REGISTRO_TESTE"\neval "$PROMPT_COMMAND"\n'
        )
        (binarios / "gnome-terminal").write_text(
            '#!/bin/sh\n[ "$1" = --window ] && [ "$2" = -- ] || exit 1\n'
            '[ -z "${PYTHONHOME-}${PYTHONPATH-}${PYTHONNOUSERSITE-}" ] || exit 1\n'
            'shift 2\ncd /\nexec "$@"\n'
        )
        for arquivo in binarios.iterdir():
            arquivo.chmod(0o755)
        caminho = f"{binarios}:{os.environ.get('PATH', os.defpath)}"
        with patch.dict(os.environ, {
            "DISPLAY": "teste", "PATH": caminho, "REGISTRO_TESTE": str(registro),
            "PYTHONHOME": sys.base_prefix, "PYTHONPATH": str(self.pasta), "PYTHONNOUSERSITE": "1",
        }):
            saida = self.terminal("\nrendu\ntrace\nsubject\nfinish\ns\n", "--treino", "linha_de_onda")
        esperado = [
            valor
            for nome in ("rendu", "traces", "subjects")
            for valor in (str(self.pasta / "t01" / nome), caminho)
        ]
        self.assertEqual(registro.read_text().splitlines(), esperado)
        self.assertEqual(saida.count("Terminal aberto em"), 3)
        self.assertIn("Exercícios resolvidos  0/1", saida)

    def test_atalhos_exibem_comando_manual_sem_ambiente_grafico(self):
        with patch.dict(os.environ, {"DISPLAY": "", "WAYLAND_DISPLAY": ""}):
            saida = self.terminal("\nrendu\ntrace\nsubject\nfinish\ns\n", "--treino", "linha_de_onda")
        self.assertEqual(saida.count("A abertura automática falhou."), 3)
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
        fonte = obter_solucao(BANCO_LINUX["count_stdin_lines"])["count_stdin_lines.c"]
        (entrega / stdin.arquivo).write_text(fonte)
        self.assertTrue(corrigir(stdin, entrega).passou)


if __name__ == "__main__":
    unittest.main()
