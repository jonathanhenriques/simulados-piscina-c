"""Interface de terminal do Simulado da Piscina."""
import argparse
import fcntl
import getpass
import os
import random
import shlex
import shutil
import signal
import sys
import time
from pathlib import Path

from .catalogo import BANCO, MODULOS, PERFIS, grupos_do_perfil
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

1. Entre no Treino para exames semanais, escolha Exam 00 e pratique linha_de_onda no nível 3.
2. Leia o enunciado. Ele mostra a pasta e o nome exato do arquivo.
3. Abra outro terminal ou um editor. Salve o arquivo .c pedido na pasta exibida.
4. Para testar no outro terminal, entre na pasta da entrega e execute

       gcc -Wall -Wextra -Werror seu_arquivo.c -o teste
       ./teste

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
    print("Conta local de treino. Use exam como usuário e senha.")
    while True:
        usuario = ler_entrada("Usuário (Enter para sair) ")
        if not usuario:
            return False
        senha = getpass.getpass("Senha ") if sys.stdin.isatty() else input("Senha ")
        if (usuario, senha) == ("exam", "exam"):
            return True
        print("Usuário ou senha incorretos. Use exam nos dois campos.")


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
    (pasta / "sessao.json").unlink(missing_ok=True)
    mostrar_status(pasta, sessao)


def trocar_e_recomecar(pasta, sessao):
    resposta = ler_entrada("Três erros seguidos. Quer tentar outro exercício do mesmo grupo? [s/N] ").lower()
    sessao.erros_seguidos = 0
    trocou = resposta in {"s", "sim"}
    if trocou:
        escolhido = random.choice(sessao.alternativas)
        sessao.alternativas.remove(escolhido)
        sessao.exercicios[sessao.resolvidos] = escolhido
        print("O código do exercício anterior continua na pasta da sessão.")
    salvar(pasta, sessao)
    return trocou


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
                if sessao.treino and sessao.alternativas and sessao.erros_seguidos >= 3:
                    if trocar_e_recomecar(pasta, sessao):
                        break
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
                        sessao.erros_seguidos = 0
                        if sessao.resolvidos < len(sessao.exercicios):
                            salvar(pasta, sessao)
                    elif sessao.treino and sessao.alternativas and resultado.conta_como_erro:
                        sessao.erros_seguidos += 1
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
        encerrar(pasta, sessao, "completa")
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


def rotulo_perfil(perfil):
    nome, minutos, _, niveis = perfil
    return f"{nome} · {minutos // 60}h · {len(niveis)} exercícios"


def praticar(raiz, rotulo, grupo):
    indice = escolher(list(grupo))
    if indice is None:
        return
    nome = grupo[indice]
    alternativas = [opcao for opcao in grupo if opcao != nome]
    jogar(*criar(raiz, rotulo, [nome], alternativas=alternativas))


def estudar_modulos(raiz):
    print("\nTreinar pelos módulos dos PDFs")
    codigos = list(MODULOS)
    indice = escolher([f"{codigo} · {MODULOS[codigo][0]}" for codigo in codigos])
    if indice is not None:
        codigo = codigos[indice]
        tema, grupo = MODULOS[codigo]
        praticar(raiz, f"Treino {codigo} · {tema}", grupo)


def treinar_prova(raiz, perfil):
    nome, minutos, pontos, niveis = perfil
    print(f"\n{rotulo_perfil(perfil)}")
    escolha = escolher(["Praticar um nível sem tempo", "Iniciar prova cronometrada"])
    if escolha == 0:
        indice = escolher([f"Nível {n + 1}" for n in range(len(niveis))])
        if indice is not None:
            grupo = grupos_do_perfil(perfil)[indice]
            praticar(raiz, f"Treino {nome} · nível {indice + 1}", grupo)
    elif escolha == 1:
        print("O cronômetro começa ao confirmar. Um acerto libera o próximo nível.")
        if ler_entrada("Iniciar a prova? [s/N] ").lower() in {"s", "sim"}:
            jogar(*criar(raiz, nome, sortear(perfil), pontos, minutos))


def treinar_semanais(raiz):
    semanais = PERFIS[:-1]
    indice = escolher([rotulo_perfil(perfil) for perfil in semanais])
    if indice is not None:
        treinar_prova(raiz, semanais[indice])


def retomar(raiz):
    sessoes = listar(raiz)
    if not sessoes:
        print("Não há sessões ativas para retomar.")
        return
    etiquetas = [
        f"{sessao.nome} | {time.strftime('%d/%m/%Y %H:%M', time.localtime(sessao.inicio))}"
        for _, sessao in sessoes
    ]
    indice = escolher(etiquetas)
    if indice is not None:
        jogar(*sessoes[indice])


def menu(raiz):
    listar(raiz)
    while True:
        print("\nSimulado da Piscina em C\n")
        escolha = escolher([
            "Treinar pelos módulos dos PDFs",
            "Treinar para os exames semanais",
            "Treinar para o exame final",
            "Retomar sessão ativa",
            "Minha primeira entrega",
        ])
        if escolha is None:
            return
        if escolha == 0:
            estudar_modulos(raiz)
        elif escolha == 1:
            treinar_semanais(raiz)
        elif escolha == 2:
            treinar_prova(raiz, PERFIS[-1])
        elif escolha == 3:
            retomar(raiz)
        else:
            print(TUTORIAL)


def main():
    dados = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    parser = argparse.ArgumentParser(prog="simulado-piscina", add_help=False)
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("--workspace", type=Path, default=dados / "simulado-piscina-c",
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
