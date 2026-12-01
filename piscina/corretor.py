# Adaptado para a edição com três modos de treino.
"""Compilação local e resultados de correção para os exercícios de C."""
import json
import os
import resource
import shlex
import shutil
import signal
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

from .banco import FORMATOS_DE_TESTE

LIMITE_BYTES = 1024 * 1024
LIMITE_EXECUCAO = 3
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

    def texto(self):
        return f"{self.titulo}\n\n{self.detalhe}".rstrip() + "\n"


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


def executar(comando, pasta, limite, stdin=None):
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
            comando, cwd=pasta, env=ambiente, stdin=entrada,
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
    if antes == b"\n" and not depois:
        explicacao = "A saída terminou antes da quebra de linha esperada."
    elif not antes and depois == b"\n":
        explicacao = "Há uma quebra de linha a mais no fim."
    else:
        valor_esperado = esperado_visivel(antes) if antes else "fim da saída"
        valor_recebido = esperado_visivel(depois) if depois else "fim da saída"
        explicacao = f"Nesse ponto, esperava {valor_esperado} e recebeu {valor_recebido}."
    return f"Primeira diferença na saída, linha {linha}, byte {coluna}. {explicacao}"


def dica_compilacao(mensagem):
    if "undeclared" in mensagem or "implicit declaration" in mensagem:
        return "Confira a grafia e se o nome foi declarado antes de ser usado."
    if "conflicting types" in mensagem:
        return "Confira o tipo de retorno e os parâmetros no protótipo do enunciado."
    if "unused" in mensagem or "not used" in mensagem:
        return "Confira se a variável ou o parâmetro precisa ser usado ou removido."
    if "limited range" in mensagem:
        return "Confira os limites do tipo. Um valor unsigned, por exemplo, nunca é negativo."
    if "expected" in mensagem:
        return "Confira os símbolos na linha indicada e no fim da linha anterior."
    if "No such file or directory" in mensagem:
        return "Confira o nome e a localização do arquivo mencionado no diagnóstico."
    return "Abra o arquivo no ponto indicado e leia o primeiro diagnóstico do compilador."


def erro_compilacao(processo, entrega, arquivo):
    if processo.expirou:
        return Resultado(False, "A compilação excedeu o tempo limite.", f"Confira o conteúdo de {entrega / arquivo}.")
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
            posicao += f", linha {ponto['line']}"
        if "column" in ponto:
            posicao += f", coluna {ponto['column']}"
        detalhe = f"{posicao}\n{dica_compilacao(mensagem)}\n\nDiagnóstico do GCC\n{mensagem}"
        for nota in diagnostico.get("children", []):
            detalhe += f"\n{nota['message']}"
        return Resultado(False, "Erro de compilação.", detalhe)
    return Resultado(False, "Erro de compilação.", f"Arquivo {entrega / arquivo}\n\n{texto[:4000]}")


def falha_teste(exercicio, caso, numero, executado):
    if exercicio.prototipo:
        argumentos = ", ".join(esperado_visivel(a.encode("utf-8")) for a in caso.entrada)
        if caso.entrada:
            reproducao = f"Valores usados na chamada de {exercicio.nome}  {argumentos}"
        else:
            reproducao = f"Chamada de {exercicio.nome} sem valores de entrada."
    else:
        reproducao = "Comando do teste\n" + shlex.join((f"./{exercicio.nome}", *caso.entrada))
    base = f"Teste {numero} de {len(exercicio.casos)}\n{reproducao}"
    if caso.stdin is not None:
        base += f"\nEntrada padrão  {esperado_visivel(caso.stdin)}"
    if executado.expirou:
        return Resultado(
            False, "Tempo de execução excedido.",
            f"{base}\nO programa ainda estava rodando após {LIMITE_EXECUCAO} segundos. "
            "Confira as condições e o avanço dos seus laços para essa entrada.",
        )
    if executado.codigo != 0:
        if executado.codigo < 0:
            sinal = signal.Signals(-executado.codigo)
            indicacao = sinal.name
            if sinal == signal.SIGSEGV:
                indicacao += ". Confira os ponteiros e os limites dos vetores"
            elif sinal == signal.SIGXFSZ:
                indicacao += ". Confira se a escrita produz dados demais"
        else:
            indicacao = f"código de saída {executado.codigo}"
        detalhe = f"{base}\nA execução terminou com {indicacao}."
        if executado.erros:
            detalhe += f"\nSaída de erro  {esperado_visivel(executado.erros)}"
        return Resultado(False, "Erro durante a execução.", detalhe)
    tipo = "Saída medida pelo teste" if exercicio.prototipo else "Saída padrão"
    detalhe = (
        f"{base}\n{tipo}\n"
        f"Esperado  {esperado_visivel(caso.saida)}\n"
        f"Recebido  {esperado_visivel(executado.saida)}\n"
    )
    if executado.saida != caso.saida:
        detalhe += diferenca(caso.saida, executado.saida)
        formato = FORMATOS_DE_TESTE.get(exercicio.nome)
        if formato:
            detalhe += f"\n{formato[0]}"
        return Resultado(False, "Resultado diferente do esperado.", detalhe)
    return Resultado(
        False, "O programa escreveu na saída de erro.",
        detalhe + f"Saída de erro recebida  {esperado_visivel(executado.erros)}",
    )


def corrigir(exercicio, entrega):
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
            False, "Arquivo de entrega não encontrado.",
            f"Salve {', '.join(ausentes)} em {entrega}. Confira o nome e a extensão dos arquivos.",
            conta_como_erro=False,
        )
    fontes = [
        f for f in arquivos
        if f.suffix == ".c" and f.is_file() and not f.is_symlink()
    ]
    if not fontes:
        esperado = exercicio.arquivo or "pelo menos um arquivo .c"
        return Resultado(
            False, "Arquivo de entrega não encontrado.",
            f"Salve {esperado} em {entrega}. Confira o nome, a extensão e a pasta antes de tentar novamente.",
            conta_como_erro=False,
        )

    with tempfile.TemporaryDirectory(prefix="piscina-correcao-") as temporaria:
        pasta = Path(temporaria)
        (pasta / "entrega").mkdir()
        for arquivo in arquivos:
            if not arquivo.is_file() or arquivo.is_symlink():
                continue
            if arquivo.stat().st_size > LIMITE_BYTES:
                return Resultado(False, "Arquivo de entrega muito grande.", f"{arquivo} excede 1 MiB.")
            shutil.copyfile(arquivo, pasta / "entrega" / arquivo.name)

        assinatura = []
        include = ""
        if exercicio.anexo:
            nome, conteudo = exercicio.anexo
            (pasta / "entrega" / nome).write_text(conteudo, encoding="utf-8")
            include = f'#include "entrega/{nome}"\n'
        if exercicio.prototipo:
            (pasta / "assinatura.h").write_text(f"{include}{exercicio.prototipo};\n", encoding="utf-8")
            assinatura = ["-include", "assinatura.h"]
        objetos = []
        for posicao, fonte in enumerate(fontes):
            objeto = f"entrega-{posicao}.o"
            comando = ["gcc", *OPCOES_C, "-fdiagnostics-format=json", *assinatura,
                       "-c", f"entrega/{fonte.name}", "-o", objeto]
            compilacao = executar(comando, pasta, 15)
            if compilacao.codigo != 0 or compilacao.expirou:
                return erro_compilacao(compilacao, entrega, fonte.name)
            objetos.append(objeto)

        definidas = set()
        chamadas = set()
        for objeto in objetos:
            simbolos = executar(["nm", "-g", "-P", objeto], pasta, 5)
            if simbolos.codigo != 0 or simbolos.expirou:
                return Resultado(False, "Falha ao verificar as funções permitidas.", "O corretor não conseguiu ler os símbolos compilados.", conta_como_erro=False)
            for linha in simbolos.saida.decode("utf-8", errors="replace").splitlines():
                nome, tipo, *_ = linha.split()
                if tipo in {"U", "w", "v"}:
                    chamadas.add(nome)
                else:
                    definidas.add(nome)
        proibidas = sorted(chamadas - definidas - set(exercicio.permitidas) - {"_GLOBAL_OFFSET_TABLE_"})
        if proibidas:
            permitidas = ", ".join(exercicio.permitidas) or "nenhuma"
            return Resultado(
                False, "Função externa fora da lista permitida.",
                f"Chamadas encontradas  {', '.join(proibidas)}\n"
                f"Funções permitidas  {permitidas}\n"
                "Procure essas chamadas nos arquivos entregues e reveja a solução.",
            )

        if exercicio.prototipo:
            driver = (
                "#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n"
                '#include "assinatura.h"\n'
                f"{exercicio.preludio}\n"
                "int main(int argc, char **argv) {\n(void)argc;\n(void)argv;\n"
                f"{exercicio.corpo_teste}\nreturn 0;\n}}\n"
            )
            (pasta / "teste.c").write_text(driver, encoding="utf-8")
            objetos.append("teste.c")
        ligacao = executar(["gcc", *OPCOES_C, *objetos, "-o", "programa"], pasta, 15)
        if ligacao.codigo != 0 or ligacao.expirou:
            alvo = exercicio.prototipo or "int main(...)"
            detalhe = ligacao.erros.decode("utf-8", errors="replace")[:4000]
            return Resultado(
                False, "Não foi possível montar o executável.",
                f"Confira se os arquivos entregues definem {alvo} exatamente uma vez.\n\n{detalhe}",
            )
        for numero, caso in enumerate(exercicio.casos, 1):
            executado = executar([str(pasta / "programa"), *caso.entrada], pasta, LIMITE_EXECUCAO, stdin=caso.stdin)
            if executado.expirou or executado.codigo != 0 or executado.saida != caso.saida or executado.erros:
                return falha_teste(exercicio, caso, numero, executado)
    return Resultado(True, "Entrega aprovada.", f"Passou em {len(exercicio.casos)} caso(s) de teste.")
