"""Compilação local e resultados de correção para os exercícios de C."""
import json
import os
import re
import resource
import shlex
import shutil
import signal
import subprocess
import tempfile
from dataclasses import dataclass, replace
from pathlib import Path

from .banco import FORMATOS_DE_TESTE
from .idioma import tr

LIMITE_BYTES = 1024 * 1024
LIMITE_EXECUCAO = 3
LIMITE_FERRAMENTAS = 15
SEPARADOR_TEXTO = "-" * 56
OPCOES_C = (
    "-std=c11", "-Wall", "-Wextra", "-Werror",
    "-fno-builtin", "-fno-stack-protector", "-fdiagnostics-color=never",
)


@dataclass(frozen=True)
class Resultado:
    passou: bool
    titulo: str
    detalhe: str
    conta_como_erro: bool = True
    dicas: tuple[str, ...] = ()
    comandos: tuple[tuple[str, ...], ...] = ()
    teste_falhou: int | None = None
    diff: tuple[str, str] | None = None

    def texto(self, *, com_dicas=True):
        partes = [self.titulo]
        if self.detalhe:
            partes.append(self.detalhe.rstrip())
        if com_dicas and self.dicas:
            partes.append(tr("Dicas", "Tips") + "\n" + "\n".join(f"- {dica}" for dica in self.dicas))
        return f"\n{SEPARADOR_TEXTO}\n".join(partes) + "\n"


@dataclass(frozen=True)
class Processo:
    codigo: int
    saida: bytes
    erros: bytes
    expirou: bool


def limitar_arquivos():
    menor = LIMITE_BYTES
    limite_atual, maximo = resource.getrlimit(resource.RLIMIT_FSIZE)
    if limite_atual != resource.RLIM_INFINITY:
        menor = min(menor, limite_atual)
    resource.setrlimit(resource.RLIMIT_FSIZE, (menor, maximo))
    _, max_core = resource.getrlimit(resource.RLIMIT_CORE)
    resource.setrlimit(resource.RLIMIT_CORE, (0, max_core))


def executar(comando, pasta, limite, stdin=None, *, programa=None):
    ambiente = {
        "PATH": os.environ.get("PATH", os.defpath),
        "LC_ALL": "C",
        "HOME": str(pasta),
        "TMPDIR": str(pasta),
    }
    with (
        tempfile.TemporaryFile(dir=pasta) as entrada,
        tempfile.TemporaryFile(dir=pasta) as saida,
        tempfile.TemporaryFile(dir=pasta) as erros,
    ):
        if stdin is not None:
            entrada.write(stdin)
            entrada.seek(0)
        with subprocess.Popen(
            comando, executable=programa, cwd=pasta, env=ambiente, stdin=entrada,
            stdout=saida, stderr=erros, start_new_session=True, preexec_fn=limitar_arquivos,
        ) as processo:
            expirou = False
            try:
                processo.wait(timeout=limite)
            except subprocess.TimeoutExpired:
                expirou = True
            finally:
                try:
                    os.killpg(processo.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                processo.wait()
        saida.seek(0)
        erros.seek(0)
        return Processo(processo.returncode, saida.read(LIMITE_BYTES), erros.read(LIMITE_BYTES), expirou)


def esperado_visivel(dados):
    try:
        texto = dados[:160].decode("utf-8")
    except UnicodeDecodeError:
        texto = repr(dados[:160])
    else:
        texto = json.dumps(texto, ensure_ascii=False)
    if len(dados) > 160:
        texto += " …"
    return texto


def diferenca(esperado, recebido):
    indice = next(
        (i for i, (a, b) in enumerate(zip(esperado, recebido)) if a != b),
        min(len(esperado), len(recebido)),
    )
    prefixo = esperado[:indice]
    linha = prefixo.count(b"\n") + 1
    coluna = len(prefixo.rsplit(b"\n", 1)[-1]) + 1
    antes = esperado[indice:indice + 1]
    depois = recebido[indice:indice + 1]
    valor_esperado = esperado_visivel(antes) if antes else tr("fim da saída", "end of output")
    valor_recebido = esperado_visivel(depois) if depois else tr("fim da saída", "end of output")
    explicacao = tr(f"Nesse ponto, esperava {valor_esperado} e recebeu {valor_recebido}.", f"Expected {valor_esperado} here, but received {valor_recebido}.")
    return tr(f"Primeira diferença na saída, linha {linha}, byte {coluna}. {explicacao}", f"First difference in output, line {linha}, byte {coluna}. {explicacao}")


def dica_compilacao(mensagem):
    if "undeclared" in mensagem or "implicit declaration" in mensagem:
        return tr("Confira a grafia e se o nome foi declarado antes de ser usado.", "Check the spelling and make sure the name is declared before use.")
    if "conflicting types" in mensagem:
        return tr("Confira o tipo de retorno e os parâmetros no protótipo do enunciado.", "Check the return type and parameters against the prototype in the prompt.")
    if "unused" in mensagem or "not used" in mensagem:
        return tr("Confira se a variável ou o parâmetro precisa ser usado ou removido.", "Check whether the variable or parameter should be used or removed.")
    if "limited range" in mensagem:
        return tr("Confira os limites do tipo. Um valor unsigned, por exemplo, nunca é negativo.", "Check the range of the type. An unsigned value cannot be negative.")
    if "expected" in mensagem:
        return tr("Confira os símbolos na linha indicada e no fim da linha anterior.", "Check the indicated line and the end of the previous line for missing symbols.")
    if "No such file or directory" in mensagem:
        return tr("Confira o nome e a localização do arquivo mencionado no diagnóstico.", "Check the name and path of the file mentioned in the diagnostic.")
    return tr("Abra o arquivo no ponto indicado e leia o primeiro diagnóstico do compilador.", "Open the file at the indicated location and read the first compiler diagnostic.")


def erro_compilacao(processo, entrega, arquivo):
    if processo.expirou:
        return Resultado(False, tr("A compilação excedeu o tempo limite.", "Compilation timed out."), str(entrega / arquivo), dicas=(tr("Confira o conteúdo do arquivo.", "Check the file contents."),))
    texto = processo.erros.decode("utf-8", errors="replace")
    try:
        diagnosticos = json.loads(texto)
    except ValueError:
        diagnosticos = []
    if diagnosticos:
        diagnostico = next((d for d in diagnosticos if d["kind"] in {"error", "fatal error"}), diagnosticos[0])
        locais = diagnostico.get("locations")
        ponto = locais[0].get("caret", {}) if locais else {}
        mensagem = diagnostico["message"]
        nome = Path(ponto.get("file", arquivo)).name
        posicao = str(entrega / nome)
        if "line" in ponto:
            posicao += tr(f", linha {ponto['line']}", f", line {ponto['line']}")
        if "column" in ponto:
            posicao += tr(f", coluna {ponto['column']}", f", column {ponto['column']}")
        rotulo = tr("Diagnóstico do GCC", "GCC diagnostic")
        detalhe = f"{posicao}\n\n{rotulo}\n{mensagem}"
        opcao = diagnostico.get("option")
        if opcao:
            detalhe += f" [{opcao}]"
        if opcao and "unused" in opcao:
            detalhe += "\n" + tr(
                "O GCC elevou o aviso de não uso a erro por causa de -Werror.",
                "GCC treated the unused-code warning as an error because of -Werror.",
            )
        for nota in diagnostico.get("children", []):
            detalhe += f"\n{nota['message']}"
        return Resultado(False, tr("Erro de compilação.", "Compilation error."), detalhe, dicas=(dica_compilacao(mensagem),))
    return Resultado(False, tr("Erro de compilação.", "Compilation error."), tr(f"Arquivo {entrega / arquivo}\n\n{texto[:4000]}", f"File {entrega / arquivo}\n\n{texto[:4000]}"))


def falha_teste(exercicio, caso, numero, executado):
    if exercicio.prototipo:
        argumentos = ", ".join(esperado_visivel(a.encode("utf-8")) for a in caso.entrada)
        if caso.entrada:
            reproducao = tr(f"Valores usados na chamada de {exercicio.nome}  {argumentos}", f"Values passed to {exercicio.nome}  {argumentos}")
        else:
            reproducao = tr(f"Chamada de {exercicio.nome} sem valores de entrada.", f"{exercicio.nome} was called without input values.")
    else:
        reproducao = tr("Comando do teste\n", "Test command\n") + shlex.join((caso.argv0 or exercicio.argv0 or f"./{exercicio.nome}", *caso.entrada))
    base = tr(f"Teste {numero} de {len(exercicio.casos)}\n{reproducao}", f"Test {numero} of {len(exercicio.casos)}\n{reproducao}")
    if caso.stdin is not None:
        base += tr(f"\nEntrada padrão  {esperado_visivel(caso.stdin)}", f"\nStandard input  {esperado_visivel(caso.stdin)}")
    if executado.expirou:
        return Resultado(
            False, tr("Tempo de execução excedido.", "Execution timed out."),
            tr(
                f"{base}\nO programa ainda estava rodando após {LIMITE_EXECUCAO} segundos.",
                f"{base}\nThe program was still running after {LIMITE_EXECUCAO} seconds.",
            ),
            dicas=(tr("Confira as condições e o avanço dos laços.", "Check loop exit conditions and control variables."),),
        )
    if executado.codigo != 0:
        dicas = ()
        if executado.codigo < 0:
            sinal = signal.Signals(-executado.codigo)
            indicacao = sinal.name
            if sinal == signal.SIGSEGV:
                dicas = (tr("Confira os ponteiros e os limites dos vetores.", "Check pointers and array bounds."),)
            elif sinal == signal.SIGXFSZ:
                dicas = (tr("Confira se a escrita produz dados demais.", "Check if your program produces too much output."),)
        else:
            indicacao = tr(f"código de saída {executado.codigo}", f"exit code {executado.codigo}")
        detalhe = tr(f"{base}\nA execução terminou com {indicacao}.", f"{base}\nThe program exited with {indicacao}.")
        if executado.erros:
            detalhe += tr(f"\nSaída de erro  {esperado_visivel(executado.erros)}", f"\nStandard error  {esperado_visivel(executado.erros)}")
        return Resultado(False, tr("Erro durante a execução.", "Runtime error."), detalhe, dicas=dicas)
    tipo = tr("Saída medida pelo teste", "Output measured by the test") if exercicio.prototipo else tr("Saída padrão", "Standard output")
    detalhe = (
        f"{base}\n{tipo}\n"
        + tr(f"Esperado  {esperado_visivel(caso.saida)}\n", f"Expected  {esperado_visivel(caso.saida)}\n")
        + tr(f"Recebido  {esperado_visivel(executado.saida)}\n", f"Received  {esperado_visivel(executado.saida)}\n")
    )
    if executado.saida != caso.saida:
        detalhe += diferenca(caso.saida, executado.saida)
        formato = FORMATOS_DE_TESTE.get(exercicio.nome.removeprefix("ft_"))
        if caso.saida.endswith(b"\n") and executado.saida == caso.saida[:-1]:
            dica = tr(
                "A saída coincide até o último caractere. Falta apenas a quebra de linha final.",
                "The output matches up to its last character. Only the final newline is missing.",
            )
        elif executado.saida == caso.saida + b"\n":
            dica = tr(
                "A saída tem uma quebra de linha extra no fim. Confira a última escrita.",
                "There is an extra newline at the end. Check the last write.",
            )
        elif b" ".join(executado.saida.split()) == b" ".join(caso.saida.split()):
            dica = tr(
                "Os valores coincidem. Confira os separadores, os espaços nas pontas e as quebras de linha.",
                "The values match. Check separators, leading and trailing spaces, and line breaks.",
            )
        else:
            dica = tr(
                "Repita o caso indicado e acompanhe o laço ou a condição que produz a primeira diferença.",
                "Repeat the reported case and follow the loop or condition that produces the first difference.",
            )
        dicas = (dica, tr(*formato)) if formato else (dica,)
        return Resultado(False, tr("Resultado diferente do esperado.", "Unexpected result."), detalhe,
                         dicas=dicas, diff=(esperado_visivel(caso.saida), esperado_visivel(executado.saida)))
    return Resultado(
        False, tr("O programa escreveu na saída de erro.", "The program wrote to standard error."),
        detalhe + tr(f"Saída de erro recebida  {esperado_visivel(executado.erros)}", f"Received on standard error  {esperado_visivel(executado.erros)}"),
    )


def montar_driver(exercicio):
    return (
        "#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n"
        '#include "assinatura.h"\n'
        f"{exercicio.preludio}\n"
        "int main(int argc, char **argv) {\n(void)argc;\n(void)argv;\n"
        f"{exercicio.corpo_teste}\nreturn 0;\n}}\n"
    )


def saida_normalizada(exercicio, saida):
    if exercicio.normalizacao != "memory-address":
        return saida
    base, separador, corpo = saida.partition(b"\n")
    if not separador or not re.fullmatch(rb"[a-f0-9]{16}", base):
        return saida
    endereco = int(base, 16)
    linhas = []
    for linha in corpo.splitlines(keepends=True):
        if not re.match(rb"[a-f0-9]{16}: ", linha):
            return saida
        offset = int(linha[:16], 16) - endereco
        if offset < 0:
            return saida
        linhas.append(f"{offset:016x}".encode("ascii") + linha[16:])
    return b"".join(linhas)


def corrigir(exercicio, entrega, *, caminho_exibido=None):
    destino = entrega if caminho_exibido is None else caminho_exibido
    if exercicio.varios_arquivos:
        arquivos = sorted(entrega.glob("*.c")) + sorted(entrega.glob("*.h"))
        nomes_obrigatorios = exercicio.obrigatorios
    else:
        arquivos = [entrega / exercicio.arquivo]
        nomes_obrigatorios = (exercicio.arquivo,)
    ausentes = [
        nome for nome in nomes_obrigatorios
        if not (entrega / nome).is_file() or (entrega / nome).is_symlink()
    ]
    if ausentes:
        return Resultado(
            False, tr("Arquivo de entrega não encontrado.", "Submission file missing."),
            tr(f"Arquivos ausentes em {destino}: {', '.join(ausentes)}.", f"Missing files in {destino}: {', '.join(ausentes)}."),
            conta_como_erro=False,
            dicas=(tr("Confira os nomes e extensões no enunciado.", "Check file names and extensions in the prompt."),),
        )
    fontes = [
        f for f in arquivos
        if f.suffix == ".c" and f.is_file() and not f.is_symlink()
    ]
    cabecalhos_entrega = [
        f for f in arquivos
        if f.suffix == ".h" and f.is_file() and not f.is_symlink()
    ]
    somente_cabecalho = bool(
        not fontes and cabecalhos_entrega and exercicio.varios_arquivos
        and exercicio.corpo_teste and not exercicio.prototipo
    )
    if not fontes and not somente_cabecalho:
        esperado = exercicio.arquivo or tr("pelo menos um arquivo .c", "at least one .c file")
        return Resultado(
            False, tr("Arquivo de entrega não encontrado.", "Submission file missing."),
            tr(f"Salve {esperado} em {destino}. Confira o nome, a extensão e a pasta antes de tentar novamente.", f"Save {esperado} in {destino}. Check the name, extension and directory before retrying."),
            conta_como_erro=False,
        )

    with tempfile.TemporaryDirectory(prefix="piscina-correcao-") as temporaria:
        pasta = Path(temporaria)
        (pasta / "entrega").mkdir()
        for arquivo in arquivos:
            if not arquivo.is_file() or arquivo.is_symlink():
                continue
            if arquivo.stat().st_size > LIMITE_BYTES:
                return Resultado(False, tr("Arquivo de entrega muito grande.", "Submission file is too large."), tr(f"{destino / arquivo.name} excede 1 MiB.", f"{destino / arquivo.name} exceeds 1 MiB."))
            shutil.copyfile(arquivo, pasta / "entrega" / arquivo.name)

        assinatura = []
        headers = [nome for nome in exercicio.obrigatorios if nome.endswith(".h")]
        if exercicio.anexo:
            nome, conteudo = exercicio.anexo
            (pasta / "entrega" / nome).write_text(conteudo, encoding="utf-8")
            headers.append(nome)
        if exercicio.prototipo:
            include = "".join(f'#include "entrega/{nome}"\n' for nome in headers)
            if "size_t" in exercicio.prototipo:
                include = "#include <stddef.h>\n" + include
            (pasta / "assinatura.h").write_text(f"{include}{exercicio.prototipo};\n", encoding="utf-8")
            assinatura = ["-include", "assinatura.h"]
        objetos = []
        comandos = []

        def compilar(comando):
            comandos.append(tuple(comando))
            return executar(comando, pasta, LIMITE_FERRAMENTAS)

        if somente_cabecalho:
            for posicao, cabecalho in enumerate(cabecalhos_entrega):
                verificador = f"_check_{posicao}.c"
                (pasta / verificador).write_text(f'#include "{cabecalho.name}"\nint _ok_{posicao} = 1;\n', encoding="utf-8")
                comando = ["gcc", *OPCOES_C, "-fdiagnostics-format=json", "-I", "entrega",
                           "-c", verificador, "-o", f"check-{posicao}.o"]
                compilacao = compilar(comando)
                if compilacao.codigo != 0 or compilacao.expirou:
                    return replace(erro_compilacao(compilacao, destino, cabecalho.name), comandos=tuple(comandos))
        for posicao, fonte in enumerate(fontes):
            objeto = f"entrega-{posicao}.o"
            comando = ["gcc", *OPCOES_C, "-fdiagnostics-format=json", *assinatura,
                       "-c", f"entrega/{fonte.name}", "-o", objeto]
            compilacao = compilar(comando)
            if compilacao.codigo != 0 or compilacao.expirou:
                return replace(erro_compilacao(compilacao, destino, fonte.name), comandos=tuple(comandos))
            objetos.append(objeto)

        definidas = set()
        chamadas = set()
        for objeto in objetos:
            simbolos = executar(["nm", "-g", "-P", objeto], pasta, LIMITE_FERRAMENTAS)
            if simbolos.expirou:
                return Resultado(
                    False, tr("A verificação das funções permitidas excedeu o tempo.", "Checking allowed functions timed out."),
                    tr(f"O utilitário nm não terminou em {LIMITE_FERRAMENTAS} segundos.", f"The nm tool did not finish within {LIMITE_FERRAMENTAS} seconds."),
                    conta_como_erro=False,
                )
            if simbolos.codigo != 0:
                return Resultado(False, tr("Falha ao verificar as funções permitidas.", "Could not check allowed functions."), tr("O corretor não conseguiu ler os símbolos compilados.", "The grader could not read the compiled symbols."), conta_como_erro=False)
            for linha in simbolos.saida.decode("utf-8", errors="replace").splitlines():
                nome, tipo, *_ = linha.split()
                if tipo in {"U", "w", "v"}:
                    chamadas.add(nome)
                else:
                    definidas.add(nome)
        proibidas = sorted(chamadas - definidas - set(exercicio.permitidas) - {"_GLOBAL_OFFSET_TABLE_"})
        if proibidas:
            permitidas = ", ".join(exercicio.permitidas) or tr("nenhuma", "none")
            return Resultado(
                False, tr("Função externa fora da lista permitida.", "External function is not allowed."),
                tr(f"Chamadas encontradas  {', '.join(proibidas)}\n", f"Calls found  {', '.join(proibidas)}\n")
                + tr(f"Funções permitidas  {permitidas}", f"Allowed functions  {permitidas}"),
                dicas=(tr("Procure essas chamadas nos arquivos entregues e reveja a solução.", "Find these calls in the files you submitted and review your solution."),),
                comandos=tuple(comandos),
            )

        if exercicio.prototipo:
            (pasta / "teste.c").write_text(montar_driver(exercicio), encoding="utf-8")
            objetos.append("teste.c")
        elif somente_cabecalho:
            (pasta / "teste.c").write_text(exercicio.corpo_teste, encoding="utf-8")
            objetos.append("teste.c")
        executavel = pasta / "programa_executavel"
        if not exercicio.prototipo and not somente_cabecalho:
            executavel = pasta / exercicio.nome
        ligacao = compilar(["gcc", *OPCOES_C, "-I", "entrega", *objetos, "-o", executavel.name])
        if ligacao.codigo != 0 or ligacao.expirou:
            alvo = exercicio.prototipo or "int main(...)"
            detalhe = ligacao.erros.decode("utf-8", errors="replace")[:4000]
            return Resultado(
                False, tr("Não foi possível montar o executável.", "Could not link the executable."),
                detalhe,
                dicas=(tr(f"Confira se os arquivos entregues definem {alvo} exatamente uma vez.", f"Check that the submitted files define {alvo} exactly once."),),
                comandos=tuple(comandos),
            )
        com_arquivos = any(c.arquivos for c in exercicio.casos)
        for numero, caso in enumerate(exercicio.casos, 1):
            destino_caso = pasta
            if com_arquivos:
                destino_caso = pasta / f"teste-{numero}"
                destino_caso.mkdir()
                for arquivo, conteudo in caso.arquivos:
                    (destino_caso / arquivo).write_text(conteudo, encoding="utf-8")
            nome = caso.argv0 or exercicio.argv0 or str(executavel)
            executado = executar([nome, *caso.entrada], destino_caso, LIMITE_EXECUCAO,
                                stdin=caso.stdin, programa=executavel)
            if exercicio.normalizacao:
                executado = replace(executado, saida=saida_normalizada(exercicio, executado.saida))
            if executado.expirou or executado.codigo != 0 or executado.saida != caso.saida or executado.erros:
                return replace(falha_teste(exercicio, caso, numero, executado),
                               comandos=tuple(comandos), teste_falhou=numero)
    return Resultado(True, tr("Entrega aprovada.", "Submission passed."),
                     tr(f"Passou em {len(exercicio.casos)} caso(s) de teste.", f"Passed {len(exercicio.casos)} test case(s)."),
                     comandos=tuple(comandos))
