"""Interface de terminal do Simulado da Piscina."""
import argparse
import fcntl
import getpass
import os
import shlex
import shutil
import signal
import sys
import time
from pathlib import Path

from .banco import BANCO, PERFIS
from .corretor import corrigir
from .sessao import criar, guardar_trace, listar, preparar, salvar, sortear


class TempoEsgotado(Exception):
    pass


AJUDA = """Comandos da sessão

  subject       Ler o enunciado atual
  subject pt    Ler em português
  subject en    Ler em inglês
  status        Ver tempo, progresso e pastas
  grademe       Corrigir o que está salvo em rendu/
  trace         Ler o resultado da última correção nesta sessão
  finish        Encerrar a sessão e mostrar o resultado
  exit          Voltar ao menu preservando a sessão
  help          Mostrar esta ajuda
"""

TUTORIAL = """Minha primeira entrega

1. Abra o Treino e escolha hello.
2. Leia o enunciado. Ele mostra a pasta e o nome exato do arquivo.
3. Abra outro terminal ou um editor. Salve hello.c na pasta exibida.
4. Para testar no outro terminal, entre na pasta da entrega e execute

       gcc -Wall -Wextra -Werror hello.c -o hello
       ./hello

5. Volte ao simulador e digite grademe. Se houver um erro, leia o trace,
   ajuste e salve o arquivo, depois tente novamente.

No trace, \\n representa quebra de linha e \\t representa tabulação.
Um exercício que pede uma função é compilado com o main do corretor.
O arquivo entregue contém a função pedida no enunciado.
"""


def interromper_no_prazo(_sinal, _frame):
    raise TempoEsgotado


def ler_entrada(mensagem, prazo=None):
    if prazo is None:
        return input(mensagem).strip()
    restante = prazo - time.time()
    if restante <= 0:
        raise TempoEsgotado
    anterior = signal.signal(signal.SIGALRM, interromper_no_prazo)
    signal.setitimer(signal.ITIMER_REAL, restante)
    try:
        return input(mensagem).strip()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, anterior)


def login():
    print("Simulado independente da Piscina")
    print("Conta local de treino. Use exame como usuário e senha.")
    while True:
        usuario = ler_entrada("Usuário (Enter para sair) ")
        if not usuario:
            return False
        senha = getpass.getpass("Senha ") if sys.stdin.isatty() else input("Senha ")
        if (usuario, senha) == ("exame", "exame"):
            return True
        print("Usuário ou senha incorretos. Use exame nos dois campos.")


def mostrar_enunciado(subjects, sessao):
    caminho = subjects / f"subject.{sessao.idioma}.txt"
    print()
    print(caminho.read_text(encoding="utf-8"), end="")
    print(f"Arquivo do enunciado  {caminho}")


def mostrar_status(pasta, sessao, exercicio=None):
    print(f"\n{sessao.nome} | {sessao.estado()}")
    print(f"Concluídos  {sessao.resolvidos}/{len(sessao.exercicios)}")
    if sessao.treino:
        print("Treino sem tempo e sem nota.")
    else:
        restante = max(0, int(sessao.prazo - time.time() + 0.999))
        horas, segundos = divmod(restante, 3600)
        minutos, segundos = divmod(segundos, 60)
        print(f"Nota  {sessao.nota}/100")
        if not sessao.encerramento:
            print(f"Tempo restante  {horas:02d}h {minutos:02d}min {segundos:02d}s")
    if exercicio:
        print(f"Exercício atual  {exercicio.nome}")
    subpasta = exercicio.nome if exercicio else ""
    print(f"Enunciados  {pasta / 'subjects' / subpasta}")
    print(f"Entrega  {pasta / 'rendu' / subpasta}")
    print(f"Traces  {pasta / 'traces'}")


def mostrar_trace(pasta):
    caminhos = sorted((pasta / "traces").glob("*.txt"))
    if not caminhos:
        print("Esta sessão ainda não tem correções. Use grademe depois de salvar o código.")
        return
    caminho = caminhos[-1]
    print(caminho.read_text(encoding="utf-8"), end="")
    print(f"Arquivo do trace  {caminho}")


def encerrar(pasta, sessao, motivo):
    sessao.encerramento = motivo
    salvar(pasta, sessao)
    mostrar_status(pasta, sessao)


def jogar(pasta, sessao):
    if sessao.encerramento:
        mostrar_status(pasta, sessao)
        return
    try:
        while sessao.resolvidos < len(sessao.exercicios):
            if sessao.expirou:
                raise TempoEsgotado
            exercicio = BANCO[sessao.exercicios[sessao.resolvidos]]
            subjects, entrega = preparar(pasta, exercicio)
            mostrar_status(pasta, sessao, exercicio)
            mostrar_enunciado(subjects, sessao)
            print(f"Para trabalhar em outro terminal, use cd {shlex.quote(str(entrega))}")
            print("Digite help para ver os comandos.")
            while True:
                comando = ler_entrada("\nexamshell> ", sessao.prazo).lower().split()
                if not comando:
                    continue
                if comando == ["grademe"]:
                    if sessao.expirou:
                        raise TempoEsgotado
                    resultado = corrigir(exercicio, entrega)
                    caminho = guardar_trace(pasta, exercicio, resultado)
                    if resultado.passou:
                        sessao.resolvidos += 1
                        if sessao.resolvidos == len(sessao.exercicios):
                            sessao.encerramento = "completa"
                        salvar(pasta, sessao)
                    print(f"\n{resultado.texto()}Arquivo do trace  {caminho}")
                    if resultado.passou:
                        break
                elif comando in (["help"], ["ajuda"]):
                    print(AJUDA)
                elif comando == ["status"]:
                    mostrar_status(pasta, sessao, exercicio)
                elif comando == ["trace"]:
                    mostrar_trace(pasta)
                elif comando[0] in {"subject", "enunciado"} and comando[1:] in ([], ["pt"], ["en"]):
                    if len(comando) == 2:
                        sessao.idioma = comando[1]
                        salvar(pasta, sessao)
                    mostrar_enunciado(subjects, sessao)
                elif comando in (["finish"], ["finalizar"]):
                    resposta = ler_entrada("Encerrar esta sessão? [s/N] ", sessao.prazo).lower()
                    if resposta in {"s", "sim"}:
                        encerrar(pasta, sessao, "manual")
                        return
                elif comando in (["exit"], ["sair"]):
                    print(f"Sessão salva em {pasta}.")
                    if not sessao.treino:
                        print("O cronômetro continua até o prazo da prova.")
                    return
                else:
                    print("Comando desconhecido. Digite help para ver os comandos.")
        mostrar_status(pasta, sessao)
    except TempoEsgotado:
        encerrar(pasta, sessao, "prazo")
    except (KeyboardInterrupt, EOFError):
        print(f"\nSessão preservada em {pasta}.")
        raise


def escolher(opcoes):
    for i, opcao in enumerate(opcoes, 1):
        print(f"{i}. {opcao}")
    print("0. Voltar")
    while True:
        resposta = ler_entrada("Escolha uma opção ")
        if resposta == "0":
            return None
        if resposta.isascii() and resposta.isdecimal() and len(resposta) <= len(str(len(opcoes))):
            indice = int(resposta) - 1
            if 0 <= indice < len(opcoes):
                return indice
        print("Digite o número de uma das opções.")


def iniciar_simulado(raiz):
    indice = escolher([f"{nome} · {minutos // 60}h · {niveis} exercícios" for nome, minutos, _, niveis, _ in PERFIS])
    if indice is None:
        return
    perfil = PERFIS[indice]
    nome, minutos, pontos, _, _ = perfil
    exercicios = sortear(perfil)
    print(f"\n{nome}. O relógio começa ao confirmar.")
    if ler_entrada("Iniciar a prova? [s/N] ").lower() in {"s", "sim"}:
        jogar(*criar(raiz, nome, exercicios, pontos, minutos))


def iniciar_treino(raiz):
    nomes = sorted(BANCO)
    print("\nExercícios disponíveis")
    for inicio in range(0, len(nomes), 5):
        print("  " + "  ".join(nomes[inicio:inicio + 5]))
    while True:
        nome = ler_entrada("Nome do exercício (Enter para voltar) ").lower()
        if not nome:
            return
        if nome in BANCO:
            jogar(*criar(raiz, f"Treino de {nome}", [nome]))
            return
        print("Esse exercício não está na lista. Confira a grafia.")


def historico(raiz):
    sessoes = listar(raiz)
    if not sessoes:
        print("Ainda não há sessões salvas.")
        return
    etiquetas = [
        f"{sessao.nome} | {sessao.estado()} | {time.strftime('%d/%m/%Y %H:%M', time.localtime(sessao.inicio))}"
        for _, sessao in sessoes
    ]
    indice = escolher(etiquetas)
    if indice is not None:
        pasta, sessao = sessoes[indice]
        jogar(pasta, sessao)


def menu(raiz):
    while True:
        print("\nSimulado da Piscina em C\n")
        escolha = escolher(["Começar simulado", "Treinar um exercício", "Minha primeira entrega", "Retomar ou consultar sessões"])
        if escolha is None:
            return
        if escolha == 0:
            iniciar_simulado(raiz)
        elif escolha == 1:
            iniciar_treino(raiz)
        elif escolha == 2:
            print(TUTORIAL)
        else:
            historico(raiz)


def main():
    dados = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    parser = argparse.ArgumentParser(prog="simulado-piscina", add_help=False)
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("--workspace", type=Path, default=dados / "simulado-piscina",
                        help="pasta para salvar as sessões")
    args = parser.parse_args()
    if args.help:
        print("Simulado local das provas em C da Piscina.\n")
        print("Para iniciar  make")
        print("Para usar outra pasta de dados  python3 -m piscina --workspace PASTA")
        return
    if not sys.platform.startswith("linux"):
        parser.exit(1, "Esta versão do simulado requer Linux.\n")
    faltam = [nome for nome in ("gcc", "nm") if not shutil.which(nome)]
    if faltam:
        parser.exit(1, f"Ferramentas ausentes  {', '.join(faltam)}. Instale GCC e binutils.\n")

    raiz = args.workspace.expanduser().resolve()
    try:
        raiz.mkdir(parents=True, exist_ok=True, mode=0o700)
        with (raiz / ".piscina.lock").open("a", encoding="utf-8") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                parser.exit(1, f"Já há um simulador usando {raiz}.\n")
            if login():
                menu(raiz)
    except (KeyboardInterrupt, EOFError):
        print("\nSimulado fechado.")
    except OSError as erro:
        parser.exit(1, f"Não foi possível acessar o ambiente do simulado. {erro}\n")


if __name__ == "__main__":
    main()
