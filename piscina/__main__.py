"""Fluxo de prova do simulador local."""
import argparse
import os
import random
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from textwrap import fill, indent

from .catalogo import (
    PROVA_LOCAL, PROVA_QUANTIDADE, PROVA_VARIADOS, RECORTES_PROVA, TREINO_LIVRE,
)
from .corretor import Resultado
from .dicas import paginas_de_dicas
from .exercicios_linux import (
    ALIASES_TEMAS, ASSUNTOS_TREINO, BANCO_LINUX, CONTEXTOS_TREINO,
    DIFICULDADES_LINUX, LISTAS_42_TREINO, MODULO_DO_EXERCICIO, NIVEIS, ORDEM_PRATICA, TEMAS,
    buscar_exercicios_linux, filtrar_treino, resolver_assunto, resolver_exercicio_linux,
)
from .entrega_git import corrigir_enviado, iniciar_git
from .sessao import (
    Sessao, caminho_enunciado, comando_compilacao, criar, criar_sorteada,
    guardar_trace, preparar,
)
from .solucoes import arquivos_esperados, copiar_solucao, obter_solucao
from .titulos import nome_exibido
from .provas42 import NIVEIS_EXAME, rotulo_estilo_exame, rotulo_nivel
from .unificado import DIFICULDADES_UNIFICADAS, ROTULO_DIFICULDADE
from .variacoes import VARIACOES, VARIACOES_POR_ID


ESPERA_CORRECAO = 5
NOME_PROJETO = "Mergulho C"
CREDITO = f"{NOME_PROJETO} · Criado com  ❤️  por Jonathan"
CORES = {"ciano": 96, "amarelo": 93, "verde": 92, "vermelho": 91}
CONFIRMACOES = {"s", "sim", "y", "yes"}
PASTAS_TERMINAL = {"rendu": "rendu", "trace": "traces", "subject": "subjects"}
SAIDAS_SESSAO = ("finish", "menu", "sair")
COMANDOS = ("status", "grademe", *SAIDAS_SESSAO)
COMANDOS_TREINO = ("pular", "dica", "solucao")
VOLTAR = object()


class TempoEsgotado(Exception):
    pass


class NavegacaoMenu(Exception):
    pass


def terminal_interativo():
    return sys.stdout.isatty() and os.environ.get("TERM") not in (None, "dumb")


def destacar(texto, cor=None):
    if terminal_interativo() and "NO_COLOR" not in os.environ:
        estilo = f"1;{CORES[cor]}" if cor else "1"
        return f"\x1b[{estilo}m{texto}\x1b[0m"
    return str(texto)


def limpar_terminal():
    if terminal_interativo():
        print("\x1b[2J\x1b[H", end="")


def pasta_documentos():
    home = Path.home()
    comando = shutil.which("xdg-user-dir")
    if comando:
        resultado = subprocess.run([comando, "DOCUMENTS"], capture_output=True, text=True)
        caminho = Path(resultado.stdout.strip())
        if resultado.returncode == 0 and caminho.is_absolute() and caminho != home:
            return caminho
    documentos = home / "Documentos"
    ingles = home / "Documents"
    return ingles if ingles.is_dir() and not documentos.is_dir() else documentos


def caminho_curto(caminho):
    if caminho.is_relative_to(Path.home()):
        texto = "~/" + shlex.quote(str(caminho.relative_to(Path.home())))
    else:
        texto = shlex.quote(str(caminho))
    return texto


def interromper_no_prazo(_sinal, _frame):
    raise TempoEsgotado


def ler_entrada(mensagem, prazo=None):
    if prazo is None:
        return input("    " + mensagem).strip()
    restante = prazo - time.time()
    if restante <= 0:
        raise TempoEsgotado
    anterior = signal.signal(signal.SIGALRM, interromper_no_prazo)
    signal.setitimer(signal.ITIMER_REAL, restante)
    try:
        return input("    " + mensagem).strip()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, anterior)


def escrever(texto="", *, flush=False):
    print(indent(texto, "    "), flush=flush)


def mostrar_navegacao(*, voltar=None, principal=False):
    opcoes = [("sair", "Encerrar")]
    if not principal:
        opcoes.insert(0, ("menu", "Menu principal"))
    if voltar:
        opcoes.insert(0, ("voltar", voltar))
    escrever("  |  ".join(f"{destacar(comando, 'amarelo')} · {rotulo}" for comando, rotulo in opcoes) + "\n")


def ler_opcao_menu(mensagem):
    resposta = ler_entrada(mensagem)
    comando = resposta.casefold()
    if comando in {"menu", "sair"}:
        raise NavegacaoMenu(comando)
    return VOLTAR if comando == "voltar" else resposta


def titulo_menu(titulo, *, nova_tela=False):
    if nova_tela and terminal_interativo():
        limpar_terminal()
    espaco = "\n" * (9 if nova_tela and not terminal_interativo() else 2)
    escrever(espaco + destacar(titulo, "ciano") + "\n")


def formatar_tempo(segundos):
    horas, resto = divmod(segundos, 3600)
    minutos, segundos = divmod(resto, 60)
    return f"{horas} h {minutos:02} min {segundos:02} s"


def mostrar_comandos(treino, largura, *, variacao=False):
    comandos = [
        ("status", "Ver progresso e tempo"),
        ("grademe", "Pedir a correção"),
        ("finish", "Continuar treino" if variacao else "Encerrar a sessão"),
        ("menu", "Encerrar e voltar ao menu principal"),
        ("sair", "Encerrar e fechar o simulador"),
    ]
    if treino:
        comandos += [
            ("pular", "Avançar com falha"),
            ("dica", "Ler a próxima dica"),
            ("solucao", "Ver o código de referência"),
        ]
    pastas = (
        ("subject", "Enunciados e anexos"),
        ("rendu", "Repositório de entrega"),
        ("trace", "Resultados das correções"),
    )
    espaco = 9

    def linha(item):
        nome, descricao = item
        return destacar(nome.ljust(espaco), "amarelo") + descricao

    coluna = espaco + max(len(descricao) for _, descricao in comandos) + 3
    largura_pastas = espaco + max(len(descricao) for _, descricao in pastas)
    titulo_pastas = "Abrir novo terminal"
    if coluna + largura_pastas <= largura:
        escrever("\n" + destacar("Comandos".ljust(coluna), "ciano") + destacar(titulo_pastas, "ciano"))
        for indice, comando in enumerate(comandos):
            texto = linha(comando)
            if indice < len(pastas):
                texto += " " * (coluna - espaco - len(comando[1])) + linha(pastas[indice])
            escrever(texto)
    else:
        for titulo, itens in (("Comandos", comandos), (titulo_pastas, pastas)):
            escrever("\n" + destacar(titulo, "ciano"))
            for item in itens:
                escrever(linha(item))


def mostrar_historico(sessao, exercicio):
    por_nivel = {}
    for tentativa in sessao.tentativas:
        por_nivel.setdefault(tentativa["nivel"], []).append(tentativa)
    por_nivel.setdefault(sessao.nivel, [])
    escrever("\n" + destacar("Exercícios", "ciano"))
    for nivel, tentativas in por_nivel.items():
        escrever(f"  Nível {nivel}")
        for numero, tentativa in enumerate(tentativas):
            if tentativa["passou"]:
                estado = destacar("Sucesso", "verde")
                pontos = f" · {sessao.pontos} pontos obtidos" if not sessao.treino else ""
            elif tentativa["pulou"]:
                estado = destacar("Pulado", "vermelho")
                pontos = " · 0 pontos obtidos" if not sessao.treino else ""
            else:
                estado = destacar("Falha", "vermelho")
                pontos = f" · {sessao.pontos} pontos possíveis" if not sessao.treino else ""
            escrever(f"    {numero}. {tentativa['nome']}{pontos} · {estado}")
        if nivel == sessao.nivel:
            pontos = f" · {sessao.pontos} pontos possíveis" if not sessao.treino else ""
            escrever(f"    {len(tentativas)}. {exercicio.nome}{pontos} · {destacar('Atual', 'amarelo')}")


def mostrar_status(pasta, sessao, exercicio):
    limpar_terminal()
    largura = max(20, shutil.get_terminal_size().columns - 4)
    escrever("\n" + destacar(f"{NOME_PROJETO} · {'Treino' if sessao.treino else 'Exame'}", "ciano"))
    escrever("-" * min(54, largura))
    escrever(f"Você está no nível {destacar(sessao.nivel, 'amarelo')}.")
    if sessao.treino:
        escrever("Você está no modo Treino, sem limite de tempo.")
    else:
        escrever("Você está no modo Exame. Sua nota será contabilizada.")
        escrever(f"Sua nota atual é {destacar(f'{sessao.nota}/100', 'verde')}.")
    resolvidos = destacar(f"{sessao.resolvidos}/{len(sessao.exercicios)}", "verde")
    progresso = f"Exercícios resolvidos  {resolvidos}"
    if sessao.treino:
        pulados = destacar(sessao.pulados, "vermelho") if sessao.pulados else "0"
        progresso += f"  ·  Pulados  {pulados}"
    escrever(progresso)
    mostrar_historico(sessao, exercicio)

    variacao = VARIACOES_POR_ID.get(exercicio.nome)
    titulo = variacao.titulo_completo() if variacao else nome_exibido(exercicio.nome)
    linha = f"Exercício atual  {titulo}"
    escrever("\n" + destacar(fill(linha, width=largura), "amarelo"))
    modulo = destacar(MODULO_DO_EXERCICIO[variacao.base if variacao else exercicio.nome], "ciano")
    dificuldade = ROTULO_DIFICULDADE[variacao.dificuldade] if variacao else DIFICULDADES_LINUX[exercicio.nome]
    escrever(f"{modulo}  ·  {dificuldade}")
    enunciado = caminho_curto(caminho_enunciado(pasta, exercicio))
    entrega = caminho_curto(pasta / "rendu" / exercicio.nome) + "/"
    correcoes = caminho_curto(pasta / "traces") + "/"
    escrever(f"\nEnunciado  {destacar(enunciado, 'ciano')}")
    escrever(f"Entrega    {destacar(entrega, 'ciano')}")
    escrever(f"Correções  {destacar(correcoes, 'ciano')}")
    escrever("\nSalve os arquivos na subpasta do exercício em rendu/.")
    escrever("Quando terminar, faça git push e use grademe para pedir a correção.")

    if sessao.treino:
        tempo = formatar_tempo(int(time.monotonic() - sessao.inicio))
        escrever(f"\nTempo decorrido  {destacar(tempo, 'ciano')}")
    else:
        segundos = max(0, int(sessao.prazo - time.time() + 0.999))
        prazo = time.strftime("%d/%m/%Y às %H:%M", time.localtime(sessao.prazo))
        escrever(f"\nA prova termina em {prazo}.")
        escrever(f"Restam {destacar(formatar_tempo(segundos), 'ciano')}.")

    mostrar_comandos(sessao.treino, largura, variacao=bool(variacao))
    escrever()


def registrar_resultado(pasta, sessao, exercicio, resultado, tentativa, resultados, *, pulou=False):
    caminho = guardar_trace(
        pasta, exercicio, resultado, sessao.nivel, tentativa, com_dicas=sessao.treino,
        comando="pular" if pulou else "grademe",
    )
    resultados[exercicio.nome] = resultado
    sessao.registrar_tentativa(passou=resultado.passou, pulou=pulou)
    return caminho


def avaliar(pasta, sessao, exercicio, entrega, tentativa, remoto, resultados):
    escrever("\nAntes de continuar, confira se os arquivos estão na pasta certa,")
    escrever("se a entrega está completa e se você já fez git push.")
    escrever("Se a entrega falhar, você continuará no mesmo exercício.")
    escrever(f"\nCompilação em {entrega.name}/  {comando_compilacao(exercicio)}")
    escrever("\n" + destacar("No terminal aberto com rendu", "ciano") + "\n")
    subpasta = shlex.quote(exercicio.nome + "/")
    escrever(f"  git status\n  git add -- {subpasta}")
    escrever('  git commit -m "Entrega do exercício"')
    escrever(f"  git status\n  git ls-files -- {subpasta}\n  git push\n")
    resposta = ler_entrada(destacar("Tem certeza? [s/y/N] ", "amarelo"), sessao.prazo)
    if resposta.lower() not in CONFIRMACOES:
        return

    limpar_terminal()
    escrever("\nCorrigindo a entrega…", flush=True)
    inicio = time.monotonic()
    resultado = corrigir_enviado(remoto, exercicio, entrega)
    espera = max(0, ESPERA_CORRECAO - (time.monotonic() - inicio))
    if sessao.prazo is not None:
        espera = min(espera, max(0, sessao.prazo - time.time()))
    time.sleep(espera)
    if sessao.expirou:
        raise TempoEsgotado

    nota_anterior = sessao.nota
    caminho = registrar_resultado(pasta, sessao, exercicio, resultado, tentativa, resultados)
    if resultado.passou:
        escrever(destacar(">>> Sucesso <<<", "verde"))
        mensagem = "Você concluiu o exercício"
        if not sessao.treino:
            mensagem += f" e ganhou {sessao.nota - nota_anterior} pontos"
        escrever(mensagem + ".")
    else:
        escrever(destacar(">>> Falha <<<", "vermelho"))
        escrever("A entrega falhou. Abra o trace para ver o resultado.")
    escrever(f"Trace salvo em {caminho_curto(caminho)}")
    if sessao.treino:
        if resultado.passou:
            variacao = VARIACOES.get(exercicio.nome)
            if variacao:
                escrever(f"\n{destacar('Praticar variação', 'ciano')} · {variacao.titulo}")
                escrever(variacao.resumo())
                resposta = ler_entrada("Digite variacao para praticar ou pressione Enter para continuar o treino. ")
                return "variacao" if resposta.lower() in {"variacao", "variação"} else None
            if exercicio.nome in VARIACOES_POR_ID:
                ler_entrada("Pressione Enter para continuar o treino. ")
                return
        elif resultado.dicas:
            resposta = ler_entrada("Aperte Enter para continuar ou digite dica para ver uma dica sobre o erro. ")
            return "dica" if resposta.lower() == "dica" else None
    aviso = (
        "Aperte Enter para ir ao próximo exercício. "
        if resultado.passou and not sessao.encerramento else "Aperte Enter para continuar. "
    )
    escrever()
    ler_entrada(aviso, None if sessao.encerramento else sessao.prazo)


def pular_exercicio(pasta, sessao, exercicio, tentativa, resultados, *, variacao=False):
    escrever()
    pergunta = ("Pular a variação e continuar o treino? [s/y/N] " if variacao else
                f"{destacar('Pular', 'vermelho')} e registrar uma {destacar('falha', 'vermelho')}? [s/y/N] ")
    if ler_entrada(pergunta, sessao.prazo).lower() not in CONFIRMACOES:
        return
    detalhe = "Pulou a variação." if variacao else "Pulou o exercício. A tentativa conta como falha e vale zero pontos."
    resultado = Resultado(False, "Exercício pulado.", detalhe)
    caminho = registrar_resultado(pasta, sessao, exercicio, resultado, tentativa, resultados, pulou=True)
    escrever(destacar("Variação pulada" if variacao else "Exercício pulado · Falha registrada", "vermelho"))
    escrever(f"Trace salvo em {caminho_curto(caminho)}")


def mostrar_solucao(pasta, exercicio, *, nova_tela=False):
    variacao = VARIACOES_POR_ID.get(exercicio.nome)
    nome_exercicio = variacao.titulo_completo() if variacao else nome_exibido(exercicio.nome)
    if nova_tela:
        titulo_menu(f"Solução de {nome_exercicio}", nova_tela=True)
    copia = copiar_solucao(pasta, exercicio)
    fontes = obter_solucao(exercicio)
    if copia is None or fontes is None:
        escrever("Ainda não há solução para este exercício.")
        return
    if not nova_tela:
        escrever(f"\nSolução de {destacar(nome_exercicio)}")
    for nome in arquivos_esperados(exercicio):
        escrever(f"\n{destacar(nome)}\n")
        print(fontes[nome].rstrip("\n"))
    escrever(f"\nArquivos da solução em {caminho_curto(copia.parent)}/\n")


def mostrar_dica(exercicio, indice, resultado=None):
    variacao = VARIACOES_POR_ID.get(exercicio.nome)
    paginas = variacao.dicas() if variacao else paginas_de_dicas(exercicio)
    tem_erro = bool(resultado and not resultado.passou and resultado.dicas)
    if tem_erro and indice == 0:
        escrever(f"\n{destacar('Dica sobre o erro', 'amarelo')} | {resultado.titulo}")
        if resultado.diff:
            esperado, recebido = resultado.diff
            escrever(f"Esperado  {esperado}\nRecebido  {recebido}")
        for dica in resultado.dicas:
            escrever(f"- {dica}")
        escrever()
        return 1
    pagina = indice - int(tem_erro)
    if pagina >= len(paginas):
        escrever("Você já viu todas as dicas deste exercício.")
        return indice
    pista, detalhes = paginas[pagina]
    rotulo = destacar(f"Dica {pagina + 1}/{len(paginas)}", "amarelo")
    escrever(f"\n{rotulo} | {pista}\n")
    if detalhes:
        escrever(destacar("Características do exercício"))
        for detalhe in detalhes:
            escrever(f"- {detalhe}")
        escrever()
    return indice + 1


def abrir_terminal_pasta(destino, rotulo):
    bash = shutil.which("bash")
    if bash is None or not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
        return False

    terminais = (
        ("gnome-terminal", "--window", "--"),
        ("xfce4-terminal", "--window", "-x"),
        ("mate-terminal", "--window", "-x"),
        ("konsole", "-e"),
        ("x-terminal-emulator", "-e"),
        ("xterm", "-e"),
    )
    # O emulador pertence ao sistema e pode usar seu próprio Python.
    ambiente = os.environ.copy()
    for variavel in ("PYTHONHOME", "PYTHONPATH", "PYTHONNOUSERSITE"):
        ambiente.pop(variavel, None)
    # Servidores de terminal podem informar sucesso antes de rodar o shell.
    # Confirme que o Bash chegou ao primeiro prompt na pasta pedida.
    with tempfile.TemporaryDirectory(prefix="mergulho-terminal-") as temporario:
        for nome, *opcoes in terminais:
            executavel = shutil.which(nome)
            if not executavel:
                continue
            pronto = Path(temporario) / nome
            shell = [
                "/bin/sh", "-c",
                r'''cd "$1" || exit
export PATH="$2" MERGULHO_TERMINAL_PRONTO="$4" PS1="$5"':\w\$ '
export PROMPT_COMMAND=': > "$MERGULHO_TERMINAL_PRONTO"; unset MERGULHO_TERMINAL_PRONTO PROMPT_COMMAND'
exec "$3" --noprofile --norc -i''',
                "mergulho", str(destino), os.environ.get("PATH", os.defpath), bash, str(pronto), rotulo,
            ]
            try:
                processo = subprocess.Popen(
                    [executavel, *opcoes, *shell], cwd=destino, env=ambiente, stdin=subprocess.DEVNULL,
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
                )
            except OSError:
                continue
            limite = time.monotonic() + 3
            while time.monotonic() < limite:
                if pronto.is_file():
                    return True
                if processo.poll() not in (None, 0):
                    break
                time.sleep(0.04)
    return False


def orientar_abertura_manual(destino):
    raiz = Path(__file__).resolve().parents[1]
    comando = f"cd {shlex.quote(str(destino))}"
    if (raiz / "runtime" / "bin" / "bash").is_file():
        comando += f" && {shlex.quote(str(raiz / 'exameshell'))} --terminal -i"
    escrever("\nA abertura automática falhou. Abra outro terminal e rode")
    escrever(f"  {comando}\n")


def jogar(pasta, sessao, remoto, *, com_solucoes=False, variacao=None):
    exercicio_preparado = None
    resultados = {}
    indice_dica = 0
    destino_saida = None
    comandos = COMANDOS + COMANDOS_TREINO if sessao.treino else COMANDOS
    try:
        while not sessao.encerramento:
            if sessao.expirou:
                raise TempoEsgotado
            exercicio = variacao.exercicio if variacao else BANCO_LINUX[sessao.exercicios[sessao.nivel]]
            if exercicio is not exercicio_preparado:
                _, entrega = preparar(
                    pasta, exercicio, treino=sessao.treino, com_solucoes=com_solucoes and sessao.treino
                )
                exercicio_preparado = exercicio
                indice_dica = 0

            tentativas = sum(t["nivel"] == sessao.nivel for t in sessao.tentativas)
            mostrar_status(pasta, sessao, exercicio)
            while True:
                comando = ler_entrada(destacar("mergulho> ", "amarelo"), sessao.prazo).lower()
                if comando == "solução":
                    comando = "solucao"
                if comando in comandos:
                    break
                if comando in {"dica", "solucao"}:
                    escrever("Dicas e soluções ficam disponíveis na revisão, após o exame.")
                elif comando == "pular":
                    escrever("No exame, resolva o exercício atual para avançar.")
                elif comando in PASTAS_TERMINAL:
                    destino = pasta / PASTAS_TERMINAL[comando]
                    if abrir_terminal_pasta(destino, comando):
                        escrever(f"Terminal aberto em {caminho_curto(destino)}/")
                    else:
                        orientar_abertura_manual(destino)
                elif comando:
                    escrever("Comando desconhecido. Use " + ", ".join((*comandos, *PASTAS_TERMINAL)) + ".")

            if comando == "grademe":
                anterior = resultados.get(exercicio.nome)
                acao = avaliar(pasta, sessao, exercicio, entrega, tentativas, remoto, resultados)
                resultado = resultados.get(exercicio.nome)
                if resultado is not anterior:
                    indice_dica = 0
                if acao == "dica":
                    indice_dica = mostrar_dica(exercicio, 0, resultado)
                    ler_entrada("Pressione Enter para voltar. ")
                elif acao == "variacao":
                    extra = VARIACOES[exercicio.nome]
                    pratica = Sessao(extra.titulo_completo(), [extra.exercicio.nome], 0, None)
                    jogar(pasta, pratica, remoto, com_solucoes=com_solucoes, variacao=extra)
            elif comando == "pular":
                pular_exercicio(pasta, sessao, exercicio, tentativas, resultados, variacao=bool(variacao))
            elif comando == "dica":
                indice_dica = mostrar_dica(exercicio, indice_dica, resultados.get(exercicio.nome))
                ler_entrada("Pressione Enter para voltar. ")
            elif comando == "solucao":
                mostrar_solucao(pasta, exercicio)
                ler_entrada("Pressione Enter para voltar. ", sessao.prazo)
            elif comando in SAIDAS_SESSAO:
                if variacao and comando == "finish":
                    return
                limpar_terminal()
                modo = "o treino" if sessao.treino else "a prova"
                destino = {"menu": " e voltar ao menu principal", "sair": " e fechar o simulador"}
                pergunta = f"{destacar('Encerrar', 'vermelho')} {modo}{destino.get(comando, '')}? [s/N] "
                resposta = ler_entrada(pergunta, sessao.prazo)
                if resposta.lower() in CONFIRMACOES:
                    sessao.encerramento = "manual"
                    if comando != "finish":
                        destino_saida = comando
    except TempoEsgotado:
        sessao.encerramento = "prazo"
    except NavegacaoMenu as saida:
        destino_saida = saida.args[0]
        if not sessao.encerramento:
            sessao.encerramento = "manual"
    except (KeyboardInterrupt, EOFError):
        if not sessao.encerramento:
            sessao.encerramento = "manual"
    if variacao:
        if destino_saida:
            raise NavegacaoMenu(destino_saida)
        return
    mostrar_resumo(pasta, sessao)
    if exercicio_preparado:
        atingidos = [BANCO_LINUX[nome] for nome in sessao.exercicios[:sessao.nivel + 1]]
        if com_solucoes and not sessao.treino:
            for exercicio in atingidos:
                copiar_solucao(pasta, exercicio)
            escrever(f"Soluções da revisão  {caminho_curto(pasta / 'solucoes')}/")
        if destino_saida is None and terminal_interativo() and sys.stdin.isatty():
            revisar(pasta, atingidos, resultados, treino=sessao.treino)
    if destino_saida:
        raise NavegacaoMenu(destino_saida)


def revisar(pasta, exercicios, resultados, *, treino=False):
    modo = "treino" if treino else "exame"
    niveis = {str(nivel): exercicio for nivel, exercicio in enumerate(exercicios, 1)}
    try:
        mostrar_navegacao()
        escolha = ler_opcao_menu(f"Abrir a revisão do {modo}? [s/N] ")
        if escolha is VOLTAR:
            raise NavegacaoMenu("menu")
        if escolha.lower() not in CONFIRMACOES:
            return
        while True:
            titulo_menu(f"Revisão do {modo}", nova_tela=True)
            for nivel, exercicio in niveis.items():
                escrever(f"  {nivel:>2}. {nome_exibido(exercicio.nome)}")
            instrucoes = f"Digite um número de 1 a {len(niveis)}." if len(niveis) > 1 else "Digite 1."
            escrever(f"\n{instrucoes} Aperte Enter para sair.\n")
            mostrar_navegacao()
            prompt = destacar("Exercício > ", "amarelo")
            escolha = ler_opcao_menu(prompt)
            while escolha and escolha is not VOLTAR and escolha not in niveis:
                escrever(instrucoes)
                escolha = ler_opcao_menu(prompt)
            if escolha is VOLTAR:
                raise NavegacaoMenu("menu")
            if not escolha:
                return
            exercicio = niveis[escolha]
            revisar_exercicio(pasta, exercicio, resultados.get(exercicio.nome))
    except (EOFError, KeyboardInterrupt):
        return


def revisar_exercicio(pasta, exercicio, resultado):
    titulo_menu(f"Revisão de {nome_exibido(exercicio.nome)}", nova_tela=True)
    escrever(resultado.texto() if resultado else "Nenhuma entrega corrigida neste exercício.")

    indice_dica = 0
    while True:
        escrever()
        for comando, descricao in (
            ("dica", "Próxima dica"),
            ("solucao", "Ver o código"),
            ("Enter", "Voltar à lista de exercícios"),
        ):
            escrever(f"{destacar(comando.ljust(9), 'amarelo')}{descricao}")
        escrever()
        mostrar_navegacao(voltar="Voltar à lista")
        escolha = ler_opcao_menu(destacar("Ação > ", "amarelo"))
        if escolha is VOLTAR or not escolha:
            return
        comando = escolha.lower()
        if comando == "dica":
            titulo_menu(f"Dicas de {nome_exibido(exercicio.nome)}", nova_tela=True)
            indice_dica = mostrar_dica(exercicio, indice_dica)
        elif comando in {"solucao", "solução"}:
            mostrar_solucao(pasta, exercicio, nova_tela=True)
        else:
            escrever("Digite dica, solucao ou aperte Enter para voltar.")


def mostrar_resumo(pasta, sessao):
    limpar_terminal()
    titulo_menu(f"{sessao.nome} · {sessao.estado()}")
    if sessao.recorte:
        escrever(f"Conteúdo da prova  {rotulo_recorte(sessao.recorte)}")
    tempo = formatar_tempo(int(time.monotonic() - sessao.inicio))
    escrever(f"Tempo utilizado  {tempo}")
    progresso = f"Exercícios resolvidos  {sessao.resolvidos}/{len(sessao.exercicios)}"
    if sessao.treino:
        progresso += f"  ·  Pulados  {sessao.pulados}"
    escrever(progresso)
    if not sessao.treino:
        escrever(f"Nota final  {sessao.nota}/100")
    erros = sum(not item["passou"] for item in sessao.tentativas)
    escrever(f"Tentativas  {len(sessao.tentativas)} · Falhas  {erros}\n")

    for nivel, chave in enumerate(sessao.exercicios[:sessao.nivel + 1]):
        tentativas = [item for item in sessao.tentativas if item["nivel"] == nivel]
        falhas = sum(not item["passou"] for item in tentativas)
        estado = "Pendente"
        if nivel < sessao.nivel:
            estado = "Pulado" if tentativas[-1]["pulou"] else "Resolvido"
        escrever(f"  {nivel + 1:2}. {nome_exibido(chave)} · {estado} · Falhas {falhas}")
    escrever(f"\nArquivos da sessão  {caminho_curto(pasta)}\n")


MAPA_DIFICULDADE_CLI = {
    "muito-facil": "easy",
    "muito facil": "easy",
    "muito fácil": "easy",
    "very_easy": "easy",
    "facil": "easy",
    "fácil": "easy",
    "easy": "easy",
    "medio": "medium",
    "médio": "medium",
    "medium": "medium",
    "avancado": "hard",
    "avançado": "hard",
    "dificil": "hard",
    "difícil": "hard",
    "hard": "hard",
}


def perguntar_opcao(opcoes, *, voltar=None, principal=False):
    validas = {str(i) for i in range(1, len(opcoes) + 1)}
    for numero, (titulo, descricao) in enumerate(opcoes, 1):
        escrever(f"{destacar(f'{numero}.', 'amarelo')} {destacar(titulo, 'ciano')}")
        if descricao:
            escrever(f"   {descricao}")
        if descricao or numero == len(opcoes):
            escrever()
    mostrar_navegacao(voltar=voltar, principal=principal)
    while True:
        opcao = ler_opcao_menu(destacar("Escolha > ", "amarelo"))
        if opcao in validas or (opcao is VOLTAR and voltar):
            return opcao
        intervalo = " ou ".join(sorted(validas)) if len(validas) <= 2 else f"de 1 a {len(validas)}"
        escrever(f"Digite {intervalo}.")


def normalizar_recorte(valor):
    codigo = valor.strip().upper()
    if codigo in {"TODOS", "ALL"}:
        return "all"
    if codigo in {"14", "VARIADOS", "FORA DAS LISTAS", "FORA DOS TEMAS"}:
        return PROVA_VARIADOS
    if codigo.isdecimal():
        codigo = f"C{codigo.zfill(2)}"
    return codigo if codigo in RECORTES_PROVA else None


def rotulo_recorte(codigo):
    if codigo == PROVA_VARIADOS:
        return "Fora dos temas"
    return "Catálogo completo" if codigo == "all" else f"Até {TEMAS[codigo.lower()][0]}"


def sortear_temas(temas, dificuldade=None):
    filtrados = []
    for titulo, nomes in temas:
        candidatos = tuple(n for n in nomes if not dificuldade or DIFICULDADES_UNIFICADAS.get(n) == dificuldade)
        if candidatos:
            filtrados.append((titulo, candidatos))
    quantidade = 4 if len(filtrados) == 1 else 2
    sorteados = [
        nomes[indice]
        for _, nomes in filtrados
        for indice in sorted(random.sample(range(len(nomes)), min(quantidade, len(nomes))))
    ]
    return sorted(dict.fromkeys(sorteados), key=NIVEIS.__getitem__)


def sortear_por_dificuldade(nivel, quantidade=10):
    candidatos = [n for n, dif in DIFICULDADES_UNIFICADAS.items() if dif == nivel]
    escolhidos = random.sample(candidatos, min(quantidade, len(candidatos)))
    return sorted(escolhidos, key=NIVEIS.__getitem__)


def escolher_dificuldade():
    titulo_menu("Dificuldade", nova_tela=True)
    opcao = perguntar_opcao(tuple((rotulo, "") for rotulo in ROTULO_DIFICULDADE.values()),
                            voltar="Voltar ao treino")
    return VOLTAR if opcao is VOLTAR else tuple(ROTULO_DIFICULDADE)[int(opcao) - 1]


def _resolver_tema(valor):
    if not valor:
        return None
    baixo = valor.lower()
    if baixo.isdecimal():
        baixo = f"c{int(baixo):02d}"
    if baixo in ALIASES_TEMAS:
        baixo = ALIASES_TEMAS[baixo]
    if baixo in TEMAS:
        return TEMAS[baixo]
    if valor.upper() in ORDEM_PRATICA:
        codigo = valor.upper()
        return TEMAS.get(codigo.lower(), (codigo, ORDEM_PRATICA[codigo]))
    return None


def escolher_filtro(rotulo, opcoes, *, inicio=1, ao_apertar_enter="todos", voltar="Voltar ao treino"):
    titulo_menu(rotulo, nova_tela=True)
    itens = [f"{i:2}. {titulo}" for i, (_, titulo) in enumerate(opcoes, inicio)]
    largura = max(map(len, itens)) + 3
    duas_colunas = len(itens) >= 8 and 2 * largura + 1 <= shutil.get_terminal_size().columns
    if duas_colunas:
        metade = (len(itens) + 1) // 2
        for i, item in enumerate(itens[:metade]):
            outra = itens[i + metade] if i + metade < len(itens) else ""
            escrever(f"{item.ljust(largura)}{outra}".rstrip())
    else:
        for item in itens:
            escrever(item)
    ultimo = inicio + len(opcoes) - 1
    instrucoes = f"Digite um número de {inicio} a {ultimo}."
    escrever(f"\n{instrucoes} Aperte Enter para {ao_apertar_enter}.\n")
    mostrar_navegacao(voltar=voltar)
    while True:
        escolha = ler_opcao_menu(destacar(f"{rotulo} > ", "amarelo"))
        if escolha is VOLTAR:
            return VOLTAR
        if not escolha:
            return None
        if escolha.isascii() and escolha.isdecimal() and len(escolha) <= max(2, len(str(ultimo))):
            numero = int(escolha)
            if inicio <= numero <= ultimo:
                return opcoes[numero - inicio][0]
        escrever(instrucoes)


def escolher_filtros():
    modelos = [(codigo, codigo) for codigo in CONTEXTOS_TREINO]
    while True:
        contexto = escolher_filtro("Modelo de lista", modelos, inicio=0)
        if contexto is VOLTAR:
            return VOLTAR
        assuntos = [(codigo, titulo) for codigo, (titulo, _) in ASSUNTOS_TREINO.items()
                    if codigo != "ponteiros" and filtrar_treino(contexto, codigo)[1]]
        while True:
            assunto = escolher_filtro("Assunto", assuntos, voltar="Voltar ao modelo de lista") if assuntos else None
            if assunto is VOLTAR:
                break
            dificuldades = [(codigo, rotulo) for codigo, rotulo in ROTULO_DIFICULDADE.items()
                            if filtrar_treino(contexto, assunto, codigo)[1]]
            anterior = "Voltar ao assunto" if assuntos else "Voltar ao modelo de lista"
            dificuldade = (escolher_filtro("Dificuldade", dificuldades, voltar=anterior)
                           if len(dificuldades) > 1 else None)
            if dificuldade is VOLTAR:
                if assuntos:
                    continue
                break
            if any((contexto, assunto, dificuldade)):
                return filtrar_treino(contexto, assunto, dificuldade)
            return TREINO_LIVRE[0], None


def treino_lista_42(codigo, dificuldade=None):
    _, grupo = LISTAS_42_TREINO[codigo]
    nomes = [nome for nome in grupo if not dificuldade or DIFICULDADES_UNIFICADAS[nome] == dificuldade]
    return f"Treino · 42 · {codigo}", nomes


def treino_nivel_exame(nivel):
    grupo = NIVEIS_EXAME[nivel] if nivel != "todos" else tuple(
        nome for nomes in NIVEIS_EXAME.values() for nome in nomes)
    rotulo = rotulo_estilo_exame(nivel) if nivel != "todos" else "Exercícios no estilo de exames"
    return f"Treino · {rotulo}", list(grupo)


def escolher_exercicio():
    while True:
        titulo_menu("Buscar exercício", nova_tela=True)
        escrever("Digite um nome, parte do nome ou Enter para ver o catálogo completo.\n")
        mostrar_navegacao(voltar="Voltar ao treino")
        while True:
            consulta = ler_opcao_menu(destacar("Busca > ", "amarelo"))
            if consulta is VOLTAR:
                return VOLTAR
            nomes = buscar_exercicios_linux(consulta)
            if nomes:
                break
            escrever("Nenhum exercício encontrado.")
        rotulo = "Resultados da busca" if consulta else "Catálogo de exercícios"
        opcoes = [(nome, f"{nome_exibido(nome)} · {MODULO_DO_EXERCICIO[nome]}") for nome in nomes]
        escolhido = escolher_filtro(rotulo, opcoes, inicio=0, ao_apertar_enter="refazer a busca", voltar="Voltar à busca")
        if escolhido is not None and escolhido is not VOLTAR:
            return escolhido


def escolher_treino(valor, dificuldade=None):
    tema = _resolver_tema(valor)
    if tema:
        titulo = tema[0]
        if dificuldade:
            titulo = f"{titulo} ({ROTULO_DIFICULDADE[dificuldade]})"
        return f"Treino · {titulo}", sortear_temas([tema], dificuldade=dificuldade)
    if valor:
        resolvido = resolver_exercicio_linux(valor)
        return TREINO_LIVRE[0], [resolvido or valor]
    while not dificuldade:
        titulo_menu("Treino", nova_tela=True)
        tipo = perguntar_opcao((
            ("Treino variado", "Dez exercícios sorteados."),
            ("Modelos e assuntos", "Escolha o que praticar."),
            ("Por dificuldade", "Escolha entre fácil, médio e difícil."),
            ("Listas da 42", "Pratique C00 a C08 na ordem de entrega."),
            ("Exercícios no estilo de exames", "Pratique com referências públicas e relatos agrupados por nível."),
            ("Buscar exercício", "Encontre um exercício pelo nome e pratique só ele."),
        ), voltar="Voltar ao menu principal")
        if tipo is VOLTAR:
            raise NavegacaoMenu("menu")
        if tipo == "1":
            return TREINO_LIVRE[0], None
        if tipo == "2":
            selecao = escolher_filtros()
            if selecao is VOLTAR:
                continue
            return selecao
        if tipo == "4":
            codigo = escolher_filtro("Listas da 42", [(c, c) for c in LISTAS_42_TREINO], inicio=0)
            if codigo is VOLTAR:
                continue
            if codigo:
                return treino_lista_42(codigo)
            return "Treino · Listas da 42", list(dict.fromkeys(
                nome for _, grupo in LISTAS_42_TREINO.values() for nome in grupo))
        if tipo == "5":
            opcoes = [(nivel, rotulo_nivel(nivel)) for nivel in NIVEIS_EXAME]
            nivel = escolher_filtro("Estilo de exame por nível", opcoes, inicio=0, ao_apertar_enter="treinar a seleção completa")
            if nivel is VOLTAR:
                continue
            return treino_nivel_exame(nivel or "todos")
        if tipo == "6":
            nome = escolher_exercicio()
            if nome is not VOLTAR:
                return TREINO_LIVRE[0], [nome]
            continue
        nivel = escolher_dificuldade()
        if nivel is not VOLTAR:
            dificuldade = nivel
    return f"Treino · {ROTULO_DIFICULDADE[dificuldade]}", sortear_por_dificuldade(dificuldade)


def main():
    parser = argparse.ArgumentParser(prog="exameshell", add_help=False)
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("--workspace", type=Path, metavar="PASTA", help="pasta para as provas (padrão: Documentos/Simulados)")
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument("--treino", nargs="?", const="", metavar="EXERCÍCIO")
    modo.add_argument("--exame", nargs="?", const="", metavar="TEMA")
    modo.add_argument("--listar-exame", nargs="?", const="todos", metavar="0–5|relatos",
                      help="lista os exercícios no estilo de exames")
    modo.add_argument("--nivel-exame", metavar="0–5|relatos|todos", help="abre o treino no estilo de exames")
    modo.add_argument("--lista", metavar="C00–C08", help="abre os exercícios da lista da 42 em ordem")
    parser.add_argument("--dificuldade", metavar="NÍVEL", help="filtra o treino por facil, medio ou dificil")
    parser.add_argument("--contexto", metavar="C00–C13", help="seleciona um contexto de treino")
    parser.add_argument("--assunto", metavar="ASSUNTO", help="filtra por assunto, como ponteiros, listas ou recursao")
    parser.add_argument("--solucoes", action="store_true")
    parser.add_argument("--git", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.help:
        print("Uso: exameshell [--exame [TEMA] | --treino [LISTA, TEMA OU EXERCÍCIO]] [--dificuldade facil|medio|dificil] [--solucoes] [--workspace PASTA]")
        print("Sem opções, escolha 1 para Exame ou 2 para Treino. Use os argumentos para abrir diretamente.")
        print("Use --exame 3 para praticar até o tema Dígitos e frações.")
        print("Use --exame 14 para exercícios fora dos temas ou --exame todos para o catálogo completo.")
        print("Use --listar-exame para ver todos os nomes ou --listar-exame 2 para ver o nível 2.")
        print("Use --nivel-exame 0–5, relatos ou todos para treinar no estilo de exames.")
        print("Use --lista C00 até C08 para praticar a lista da 42 na ordem dos exercícios.")
        print("Em Treino, escolha Buscar exercício para procurar nomes e abrir um exercício.")
        print("Nos submenus, use voltar para retornar, menu para ir ao início ou sair para fechar.")
        print("Use --treino [0..13, fora-dos-temas ou EXERCÍCIO] e opcionalmente --dificuldade.")
        print('Para abrir pelo título, use --treino "Buscar marcador".')
        print("Para combinar filtros de treino, use --contexto C01 --assunto ponteiros --dificuldade facil.")
        print("Use --solucoes para salvar soluções no treino ou depois do exame. As pastas ficam em Documentos/Simulados.")
        return
    if args.listar_exame is not None:
        nivel = args.listar_exame.strip().lower()
        if nivel not in NIVEIS_EXAME and nivel != "todos":
            parser.error("Nível de exame inválido. Use 0 a 5 ou relatos.")
        niveis = NIVEIS_EXAME if nivel == "todos" else (nivel,)
        for chave in niveis:
            print(rotulo_estilo_exame(chave))
            for nome in NIVEIS_EXAME[chave]:
                titulo = nome_exibido(nome)
                print(f"  {titulo}" if titulo == nome else f"  {titulo}  [--treino {nome}]")
        return
    if not sys.platform.startswith("linux"):
        parser.exit(1, "Esta versão do simulador requer Linux.\n")
    recorte = normalizar_recorte(args.exame) if args.exame else None
    if args.exame and recorte is None:
        parser.error("Conteúdo da prova inválido. Use 0 a 13, 14 (Fora dos temas) ou todos.")
    dificuldade_cli = None
    if args.dificuldade:
        dificuldade_cli = MAPA_DIFICULDADE_CLI.get(args.dificuldade.strip().lower())
        if not dificuldade_cli:
            parser.exit(2, f"Dificuldade desconhecida: {args.dificuldade}. Use facil, medio ou dificil.\n")
    valor_treino = args.treino.strip() if args.treino else None
    treino_filtrado = None
    if args.lista is not None:
        codigo = args.lista.strip().upper()
        if codigo not in LISTAS_42_TREINO:
            parser.error("Lista inválida. Escolha de C00 a C08.")
        treino_filtrado = treino_lista_42(codigo, dificuldade_cli)
    if args.nivel_exame is not None:
        nivel = args.nivel_exame.strip().lower()
        if nivel not in NIVEIS_EXAME and nivel != "todos":
            parser.error("Nível de exame inválido. Use 0 a 5, relatos ou todos.")
        treino_filtrado = treino_nivel_exame(nivel)
    if args.contexto is not None or args.assunto is not None:
        if args.exame is not None or args.lista is not None or args.nivel_exame is not None or valor_treino:
            parser.error("Use --contexto e --assunto com --treino sem valor ou diretamente.")
        contexto = args.contexto.strip().upper() if args.contexto is not None else None
        if contexto is not None and contexto not in CONTEXTOS_TREINO:
            parser.error("Contexto inválido. Escolha de C00 a C13.")
        assunto = resolver_assunto(args.assunto) if args.assunto is not None else None
        if args.assunto is not None and assunto is None:
            parser.error(f"Assunto inválido. Escolha entre {', '.join(ASSUNTOS_TREINO)}.")
        treino_filtrado = filtrar_treino(contexto, assunto, dificuldade_cli)
        if not treino_filtrado[1]:
            parser.error("Nenhum exercício coincide com os filtros escolhidos.")
    if valor_treino and resolver_exercicio_linux(valor_treino) is None and _resolver_tema(valor_treino) is None:
        parser.exit(2, f"Exercício desconhecido: {args.treino}. Confira o nome no catálogo ou no guia Linux.\n")
    if valor_treino and valor_treino.upper() in CONTEXTOS_TREINO:
        treino_filtrado = filtrar_treino(valor_treino.upper(), dificuldade=dificuldade_cli)
        if not treino_filtrado[1]:
            parser.error("Nenhum exercício coincide com os filtros escolhidos.")
    faltam = [nome for nome in ("gcc", "nm", "git") if not shutil.which(nome)]
    if faltam:
        parser.exit(1, f"Ferramentas ausentes: {', '.join(faltam)}. Instale as ferramentas indicadas.\n")

    raiz = (args.workspace or pasta_documentos() / "Simulados").expanduser().resolve()
    abrir_exame = args.exame is not None
    abrir_treino = args.treino is not None or treino_filtrado is not None
    try:
        raiz.mkdir(parents=True, exist_ok=True)
        while True:
            try:
                titulo_menu(NOME_PROJETO)
                exame = abrir_exame
                if not abrir_exame and not abrir_treino:
                    _, minutos, pontos = PROVA_LOCAL
                    duracao = f"{minutos // 60} horas" if minutos % 60 == 0 else f"{minutos} minutos"
                    exame = perguntar_opcao((
                        ("Exame", f"{PROVA_QUANTIDADE} exercícios · {duracao} · {pontos} pontos por acerto"),
                        ("Treino", "Sem limite de tempo."),
                    ), principal=True) == "1"
                if exame:
                    pasta, sessao = criar_sorteada(raiz, PROVA_LOCAL, recorte=recorte or "all")
                else:
                    nome_treino, selecionados = treino_filtrado or escolher_treino(valor_treino, dificuldade=dificuldade_cli)
                    if selecionados == []:
                        parser.error("Nenhum exercício coincide com os filtros escolhidos.")
                    if selecionados is None:
                        pasta, sessao = criar_sorteada(raiz, TREINO_LIVRE)
                    else:
                        pasta, sessao = criar(raiz, nome_treino, selecionados)
                remoto = iniciar_git(pasta)
                jogar(pasta, sessao, remoto, com_solucoes=args.solucoes)
            except NavegacaoMenu as pedido:
                if pedido.args[0] == "sair":
                    print("\nSimulador fechado.")
                    break
                abrir_exame = abrir_treino = False
                recorte = treino_filtrado = valor_treino = dificuldade_cli = None
            else:
                break
    except (KeyboardInterrupt, EOFError):
        print("\nSimulador fechado.")
    except subprocess.CalledProcessError as erro:
        print("Não foi possível preparar o repositório Git da sessão.", file=sys.stderr)
        if erro.stderr:
            print(erro.stderr.decode(errors="replace").strip(), file=sys.stderr)
        raise SystemExit(1) from erro
    except OSError as erro:
        parser.exit(1, f"Não foi possível acessar os arquivos da prova. {erro}\n")
    escrever(CREDITO + "\n\n\n")


if __name__ == "__main__":
    main()
