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
from .exportar_web import TEMAS_EN
from .idioma import idioma, tr
from .preferencias import GUIA, GUIA_MINUTOS, PADRAO, PAUSA_MAXIMA, PAUSAS, SENHA, SENHA_ANTERIOR, USUARIO, carregar
from .preferencias import salvar as salvar_preferencias
from .sessao import criar, guardar_trace, listar, preparar, salvar, sortear


opcoes = dict(PADRAO)


class TempoEsgotado(Exception):
    pass


AJUDA_PT = """Comandos da sessão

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

TUTORIAL_PT = """Minha primeira entrega

1. Comece pela prova guiada abaixo. O primeiro exercício é linha_de_onda.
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


AJUDA_EN = """Session commands

  subject       Read the current prompt
  subject pt    Read in Portuguese
  subject en    Read in English
  status        Show time, progress and folders
  grademe       Grade the code saved in rendu/
  trace         Show the latest grading result
  finish        End the session and show the result
  exit          Go to the menu and keep the session
  help          Show this help
"""

TUTORIAL_EN = """First submission

Read the prompt and use the indicated directory and file name.
Save your C file from another terminal or editor, then enter grademe.
When a test fails, read the trace and fix the first reported difference.
The guided exam gives you ten minutes to practice this workflow.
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
    print(tr("Simulado independente da Piscina", "Piscina C"))
    print(tr(f"Conta de treino  {USUARIO} / {SENHA}", f"Demo account  {USUARIO} / {SENHA}"))
    while True:
        usuario = ler_entrada(tr("Usuário (Enter para sair) ",  "Username (Enter to exit) "))
        if not usuario:
            return False
        senha = getpass.getpass(tr("Senha ",  "Password ")) if sys.stdin.isatty() else input(tr("Senha ",  "Password "))
        if usuario == USUARIO and senha in (SENHA, SENHA_ANTERIOR):
            return True
        print(tr("Usuário ou senha incorretos.", "Incorrect username or password."))


def mostrar_enunciado(subjects, sessao):
    caminho = subjects / f"subject.{sessao.idioma}.txt"
    print()
    print(caminho.read_text(encoding="utf-8"), end="")
    print(tr(f"Arquivo do enunciado  {caminho}", f"Prompt file  {caminho}"))


def mostrar_status(pasta, sessao, exercicio=None):
    print(f"\n{sessao.nome} | {sessao.estado()}")
    print(tr(f"Concluídos  {sessao.resolvidos}/{len(sessao.exercicios)}", f"Completed  {sessao.resolvidos}/{len(sessao.exercicios)}"))
    if sessao.treino:
        print(tr("Treino sem tempo e sem nota.", "Practice without a timer or score."))
    else:
        restante = max(0, int(sessao.prazo - time.time() + 0.999))
        horas, segundos = divmod(restante, 3600)
        minutos, segundos = divmod(segundos, 60)
        if sessao.pontos:
            print(tr(f"Nota  {sessao.nota}/100", f"Score  {sessao.nota}/100"))
        if not sessao.encerramento:
            fim = time.strftime("%d/%m/%Y %H:%M:%S", time.localtime(sessao.prazo))
            print(f"{tr('Encerramento', 'Ends at')}  {fim}")
            print(tr(f"Tempo restante  {horas:02d}h {minutos:02d}min {segundos:02d}s", f"Time left  {horas:02d}h {minutos:02d}min {segundos:02d}s"))
    if sessao.tentativas:
        print(tr("Tentativas da sessão", "Session attempts"))
        for tentativa in sessao.tentativas:
            passou = tentativa["passou"]
            estado = tr("Sucesso", "Success") if passou else tr("Falha", "Failure")
            if sys.stdout.isatty() and "NO_COLOR" not in os.environ:
                estado = f"\x1b[{32 if passou else 31}m{estado}\x1b[0m"
            print(f"  {tr('Nível', 'Level')} {tentativa['nivel']} · {tentativa['nome']} · {estado}")
    if exercicio:
        print(f"{tr('Nível atual', 'Current level')}  {sessao.resolvidos + 1}")
        if sessao.pontos:
            print(f"{tr('Pontos em jogo', 'Points available')}  {min(sessao.pontos, 100 - sessao.nota)}")
        print(tr(f"Exercício atual  {exercicio.nome}", f"Current exercise  {exercicio.nome}"))
    subpasta = exercicio.nome if exercicio else ""
    print(tr(f"Enunciados  {pasta / 'subjects' / subpasta}", f"Prompts  {pasta / 'subjects' / subpasta}"))
    print(tr(f"Entrega  {pasta / 'rendu' / subpasta}", f"Submission  {pasta / 'rendu' / subpasta}"))
    print(f"Traces  {pasta / 'traces'}")


def mostrar_trace(pasta):
    caminhos = sorted((pasta / "traces").glob("*.txt"))
    if not caminhos:
        print(tr("Esta sessão ainda não tem correções. Use grademe depois de salvar o código.", "This session has no grading results. Save your code and use grademe."))
        return
    caminho = caminhos[-1]
    print(caminho.read_text(encoding="utf-8"), end="")
    print(tr(f"Arquivo do trace  {caminho}", f"Trace file  {caminho}"))


def encerrar(pasta, sessao, motivo):
    sessao.encerramento = motivo
    (pasta / "sessao.json").unlink(missing_ok=True)
    mostrar_status(pasta, sessao)


def trocar_e_recomecar(pasta, sessao):
    resposta = ler_entrada(tr("Três erros seguidos. Quer tentar outro exercício do mesmo grupo? [s/N] ",  "Three consecutive errors. Try another exercise in this group? [y/N] ")).lower()
    sessao.erros_seguidos = 0
    trocou = resposta in {"s", "sim", "y", "yes"}
    if trocou:
        escolhido = random.choice(sessao.alternativas)
        sessao.alternativas.remove(escolhido)
        sessao.exercicios[sessao.resolvidos] = escolhido
        print(tr("O código do exercício anterior continua na pasta da sessão.", "Your previous code is still in the session folder."))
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
            print(tr(f"Para trabalhar em outro terminal, use cd {shlex.quote(str(entrega))}", f"To work in another terminal, use cd {shlex.quote(str(entrega))}"))
            print(tr("Digite help para ver os comandos.", "Type help to see commands."))
            while True:
                if sessao.treino and opcoes["offerSwitch"] and sessao.alternativas and sessao.erros_seguidos >= 3:
                    if trocar_e_recomecar(pasta, sessao):
                        break
                comando = ler_entrada("\nexam> ", sessao.prazo).lower().split()
                if not comando:
                    continue
                if comando == ["grademe"]:
                    if sessao.expirou:
                        raise TempoEsgotado
                    if sessao.proxima_tentativa > time.time():
                        espera = max(1, int(sessao.proxima_tentativa - time.time() + 0.999))
                        print(tr(f"Aguarde {espera}s antes de tentar de novo.", f"Wait {espera}s before trying again."))
                        continue
                    resultado = corrigir(exercicio, entrega)
                    if sessao.expirou:
                        raise TempoEsgotado
                    caminho = guardar_trace(pasta, exercicio, resultado)
                    if resultado.passou or resultado.conta_como_erro:
                        sessao.tentativas.append({"nivel": sessao.resolvidos + 1,
                                                   "nome": exercicio.nome, "passou": resultado.passou})
                    if resultado.passou:
                        sessao.resolvidos += 1
                        sessao.erros_seguidos = 0
                        sessao.proxima_tentativa = 0
                        if sessao.resolvidos < len(sessao.exercicios):
                            salvar(pasta, sessao)
                    elif resultado.conta_como_erro:
                        if not sessao.treino:
                            sessao.erros_seguidos += 1
                            fator = max(1, sessao.erros_seguidos - 1) if opcoes["progressiveCooldown"] else 1
                            sessao.proxima_tentativa = time.time() + min(PAUSA_MAXIMA, opcoes["cooldown"] * fator)
                        elif opcoes["offerSwitch"] and sessao.alternativas:
                            sessao.erros_seguidos += 1
                        salvar(pasta, sessao)
                    print(tr(f"\n{resultado.texto()}Arquivo do trace  {caminho}", f"\n{resultado.texto()}Trace file  {caminho}"))
                    if resultado.passou:
                        break
                elif comando in (["help"], ["ajuda"]):
                    print(tr(AJUDA_PT, AJUDA_EN))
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
                    resposta = ler_entrada(tr("Encerrar esta sessão? [s/N] ",  "Finish this session? [y/N] "), sessao.prazo).lower()
                    if resposta in {"s", "sim", "y", "yes"}:
                        encerrar(pasta, sessao, "manual")
                        return
                elif comando in (["exit"], ["sair"]):
                    print(tr(f"Sessão salva em {pasta}.", f"Session saved in {pasta}."))
                    if not sessao.treino:
                        print(tr("O cronômetro continua até o prazo da prova.", "The clock runs until the exam deadline."))
                    return
                else:
                    print(tr("Comando desconhecido. Digite help para ver os comandos.", "Unknown command. Type help to see commands."))
        encerrar(pasta, sessao, "completa")
    except TempoEsgotado:
        encerrar(pasta, sessao, "prazo")
    except (KeyboardInterrupt, EOFError):
        print(tr(f"\nSessão preservada em {pasta}.", f"\nSession preserved in {pasta}."))
        raise


def escolher(opcoes):
    for i, opcao in enumerate(opcoes, 1):
        print(f"{i}. {opcao}")
    print(tr("0. Voltar", "0. Back"))
    while True:
        resposta = ler_entrada(tr("Escolha uma opção ",  "Choose an option "))
        if resposta == "0":
            return None
        if resposta.isascii() and resposta.isdecimal() and len(resposta) <= len(str(len(opcoes))):
            indice = int(resposta) - 1
            if 0 <= indice < len(opcoes):
                return indice
        print(tr("Digite o número de uma das opções.", "Enter one of the option numbers."))


def rotulo_perfil(perfil):
    nome, minutos, _, niveis = perfil
    nome = tr(nome, "Final exam" if nome == "Exame final" else nome)
    return tr(f"{nome} · {minutos // 60}h · {len(niveis)} exercícios", f"{nome} · {minutos // 60}h · {len(niveis)} exercises")


def praticar(raiz, rotulo, grupo):
    indice = escolher(list(grupo))
    if indice is None:
        return
    nome = grupo[indice]
    alternativas = [opcao for opcao in grupo if opcao != nome]
    nova_sessao(raiz, rotulo, [nome], alternativas=alternativas)


def estudar_modulos(raiz):
    print(tr("\nTreinar pelos módulos dos PDFs", "\nPractice by PDF module"))
    codigos = list(MODULOS)
    temas = [tr(MODULOS[codigo][0], ingles) for codigo, ingles in zip(codigos, TEMAS_EN, strict=True)]
    indice = escolher([f"{codigo} · {tema}" for codigo, tema in zip(codigos, temas, strict=True)])
    if indice is not None:
        codigo = codigos[indice]
        _, grupo = MODULOS[codigo]
        praticar(raiz, f"{codigo} · {temas[indice]}", grupo)


def treinar_prova(raiz, perfil):
    nome, minutos, pontos, niveis = perfil
    print(f"\n{rotulo_perfil(perfil)}")
    escolha = escolher([tr("Praticar um nível sem tempo", "Practice a level without a timer"), tr("Iniciar prova cronometrada", "Start a timed exam")])
    if escolha == 0:
        indice = escolher([tr(f"Nível {n + 1}", f"Level {n + 1}") for n in range(len(niveis))])
        if indice is not None:
            grupo = grupos_do_perfil(perfil)[indice]
            praticar(raiz, tr(f"Treino {nome} · nível {indice + 1}", f"Practice {nome} · level {indice + 1}"), grupo)
    elif escolha == 1:
        print(tr("O cronômetro começa ao confirmar. Um acerto libera o próximo nível.", "The clock starts on confirmation. A pass unlocks the next level."))
        if ler_entrada(tr("Iniciar a prova? [s/N] ",  "Start the exam? [y/N] ")).lower() in {"s", "sim", "y", "yes"}:
            nova_sessao(raiz, nome, sortear(perfil), pontos, minutos)


def treinar_semanais(raiz):
    semanais = PERFIS[:-1]
    indice = escolher([rotulo_perfil(perfil) for perfil in semanais])
    if indice is not None:
        treinar_prova(raiz, semanais[indice])


def retomar(raiz):
    sessoes = listar(raiz)
    if not sessoes:
        print(tr("Não há sessões ativas para retomar.", "There are no active sessions to resume."))
        return
    etiquetas = [
        f"{sessao.nome} | {time.strftime('%d/%m/%Y %H:%M', time.localtime(sessao.inicio))}"
        for _, sessao in sessoes
    ]
    indice = escolher(etiquetas)
    if indice is not None:
        jogar(*sessoes[indice])



def nova_sessao(raiz, nome, exercicios, pontos=0, minutos=None, alternativas=()):
    if listar(raiz):
        print(tr("Já há uma sessão ativa. Retome-a para continuar ou encerrar.",
                 "There is an active session. Resume it to continue or finish."))
        return
    pasta, sessao = criar(raiz, nome, exercicios, pontos, minutos, alternativas)
    sessao.idioma = opcoes["language"]
    salvar(pasta, sessao)
    jogar(pasta, sessao)


def iniciar_guia(raiz):
    print(tr(TUTORIAL_PT, TUTORIAL_EN))
    resposta = ler_entrada(tr("Iniciar o guia de dez minutos? [s/N] ", "Start the ten-minute guide? [y/N] "))
    if resposta.lower() in {"s", "sim", "y", "yes"}:
        nova_sessao(raiz, tr("Prova guiada", "Guided exam"), list(GUIA), minutos=GUIA_MINUTOS)


def configurar(raiz):
    while True:
        print(tr("\nConfigurações", "\nSettings"))
        lingua = "Português" if opcoes["language"] == "pt" else "English"
        troca = tr("ativada", "on") if opcoes["offerSwitch"] else tr("desativada", "off")
        pausa = opcoes["cooldown"]
        escolha = escolher([
            tr(f"Idioma · {lingua}", f"Language · {lingua}"),
            tr(f"Troca após três erros · {troca}", f"Switch after three errors · {troca}"),
            tr(f"Intervalo entre tentativas · {pausa}s", f"Delay between attempts · {pausa}s"),
            tr("Alternar intervalo progressivo", "Toggle progressive delay") + (" ✓" if opcoes["progressiveCooldown"] else ""),
        ])
        if escolha is None:
            return
        if escolha == 0:
            indice = escolher(["Português", "English"])
            if indice is not None:
                opcoes["language"] = ("pt", "en")[indice]
                idioma.set(opcoes["language"])
        elif escolha == 1:
            opcoes["offerSwitch"] = not opcoes["offerSwitch"]
        elif escolha == 2:
            indice = escolher([f"{s}s" for s in PAUSAS])
            if indice is not None:
                opcoes["cooldown"] = PAUSAS[indice]
        else:
            opcoes["progressiveCooldown"] = not opcoes["progressiveCooldown"]
        salvar_preferencias(raiz, opcoes)


def menu(raiz):
    listar(raiz)
    while True:
        print(tr("\nPiscina C · Treino no terminal", "\nPiscina C · Terminal practice"))
        print(tr("Criado com ❤️ por Jonathan\n", "Made with ❤️ by Jonathan\n"))
        escolha = escolher([
            tr("Treinar pelos módulos dos PDFs", "Practice by PDF module"),
            tr("Treinar para os exames semanais", "Practice weekly exams"),
            tr("Treinar para o exame final", "Practice for the final exam"),
            tr("Retomar sessão ativa", "Resume a session"),
            tr("Minha primeira entrega", "First submission"),
            tr("Configurações", "Settings"),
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
        elif escolha == 4:
            iniciar_guia(raiz)
        else:
            configurar(raiz)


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
            opcoes.update(carregar(raiz))
            idioma.set(opcoes["language"])
            if login():
                menu(raiz)
    except (KeyboardInterrupt, EOFError):
        print(tr("\nSimulado fechado.", "\nSimulator closed."))
    except OSError as erro:
        parser.exit(1, f"Não foi possível acessar o ambiente do simulado. {erro}\n")


if __name__ == "__main__":
    main()
