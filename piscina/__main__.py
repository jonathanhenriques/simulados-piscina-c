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
from textwrap import indent

from .catalogo import (
    PROVA_LOCAL, PROVA_QUANTIDADE, PROVA_VARIADOS, RECORTES_PROVA, TREINO_LIVRE, grupos_do_perfil,
)
from .dicas import dicas_para
from .exercicios_linux import (
    ALIASES_TEMAS, ASSUNTOS_TREINO, BANCO_LINUX, CONTEXTOS_TREINO,
    DIFICULDADES_LINUX, MODULO_DO_EXERCICIO, NIVEIS, ORDEM_PRATICA, TEMAS,
    filtrar_treino, resolver_assunto, resolver_exercicio_linux,
)
from .entrega_git import corrigir_enviado, iniciar_git
from .sessao import (
    caminho_enunciado, comando_compilacao, criar, criar_sorteada,
    guardar_trace, preparar,
)
from .solucoes import arquivos_esperados, copiar_solucao, obter_solucao, tem_solucao
from .titulos import titulo_exercicio
from .unificado import DIFICULDADES_UNIFICADAS, MODULOS_UNIFICADOS, ROTULO_DIFICULDADE


ESPERA_CORRECAO = 5
NOME_PROJETO = "Mergulho C"
CREDITO = f"{NOME_PROJETO} · Criado com  ❤️  por Jonathan"
CORES = {"verde": 32, "vermelho": 31, "amarelo": 33, "roxo": 35, "ciano": 36}
CONFIRMACOES = {"s", "sim", "y", "yes"}
EXEMPLO_GIT = """Exemplo de entrega com Git, a partir da pasta rendu/

  git add .
  git commit -m "Entrega do exercício"
  git status
  git ls-files
  git push
"""
PASTAS_TERMINAL = {"rendu": "rendu", "trace": "traces", "subject": "subjects"}
COMANDOS = (
    ("status", "Atualiza o progresso da sessão e o relógio do exame."),
    ("grademe", "Pede a correção do exercício enviado com git push."),
    *((comando, f"Abre um novo terminal em {pasta}/.") for comando, pasta in PASTAS_TERMINAL.items()),
    ("finish", "Encerra a sessão e mostra o resultado final."),
)
COMANDOS_TREINO = (
    ("dica", "Mostra a próxima dica do exercício."),
    ("solucao", "Mostra o código da solução no terminal."),
)
LIMITE_TEMAS = 5


class TempoEsgotado(Exception):
    pass


def terminal_interativo():
    return sys.stdout.isatty() and os.environ.get("TERM") not in (None, "dumb")


def colorir(texto, cor, *, destaque=False):
    if terminal_interativo() and "NO_COLOR" not in os.environ:
        estilo = f"1;{CORES[cor]}" if destaque else CORES[cor]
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
    return colorir(texto, "ciano")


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


def mostrar_tentativa(numero, nome, pontuacao, estado, cor):
    titulo = titulo_exercicio(nome)
    escrever(f"    {colorir(numero, 'verde')}: {titulo}{pontuacao} ({colorir(estado, cor)})")


def formatar_tempo(segundos):
    horas, resto = divmod(segundos, 3600)
    minutos, segundos = divmod(resto, 60)
    return f"{horas} h {minutos:02} min {segundos:02} s"


def mostrar_status(pasta, sessao, exercicio=None, tentativas_no_nivel=0):
    limpar_terminal()
    escrever(f"{sessao.nome} · {sessao.estado()}\n")
    if exercicio:
        escrever(f"Você está no nível {colorir(sessao.resolvidos, 'verde')}.")
        modo = "Treino sem limite de tempo" if sessao.treino else "Simulação cronometrada"
        escrever(f"Modo de execução  {colorir(modo, 'roxo')}")
    if not sessao.treino:
        if sessao.recorte:
            escrever(f"Conteúdo da prova  {rotulo_recorte(sessao.recorte)}")
        escrever(f"Nota atual  {colorir(f'{sessao.nota}/100', 'verde')}")
    progresso = f"{sessao.resolvidos}/{len(sessao.exercicios)}"
    escrever(f"Exercícios concluídos  {colorir(progresso, 'verde')}")

    pontuacao = "" if sessao.treino else f" por {sessao.pontos} pontos possíveis"
    if sessao.tentativas or exercicio:
        escrever("\nExercícios e tentativas")
        nivel_anterior = None
        numero = 0
        for tentativa in sessao.tentativas:
            nivel = tentativa["nivel"] - 1
            if nivel != nivel_anterior:
                escrever("  " + colorir(f"Nível {nivel}:", "verde"))
                nivel_anterior = nivel
                numero = 0
            estado, cor = ("Sucesso", "verde") if tentativa["passou"] else ("Falha", "vermelho")
            mostrar_tentativa(numero, tentativa["nome"], pontuacao, estado, cor)
            numero += 1
        if exercicio:
            if sessao.resolvidos != nivel_anterior:
                escrever("  " + colorir(f"Nível {sessao.resolvidos}:", "verde"))
            mostrar_tentativa(tentativas_no_nivel, exercicio.nome, pontuacao, "Atual", "ciano")

    if exercicio:
        nome = colorir(titulo_exercicio(exercicio.nome), "amarelo")
        modulo = MODULO_DO_EXERCICIO.get(exercicio.nome, "—")
        dificuldade = DIFICULDADES_LINUX.get(exercicio.nome, "Médio")
        escrever(f"\n{colorir('Exercício atual', 'amarelo')}  {nome}{pontuacao}.")
        escrever(f"Módulo  {colorir(modulo, 'ciano')} · Dificuldade  {colorir(dificuldade, 'roxo')}")
        enunciado = caminho_enunciado(pasta, exercicio)
        rendu = pasta / "rendu"
        entrega = caminho_curto(rendu / exercicio.nome)
        escrever(f"O {colorir('subject', 'verde')} do enunciado está em")
        escrever(f"  {caminho_curto(enunciado)}")
        escrever("\nEntregue seus arquivos em uma subpasta do repositório Git")
        escrever("com o mesmo nome do exercício.")
        escrever(f"  {entrega}/")
        escrever("Depois de salvar os arquivos, ainda é preciso fazer git push.")
        escrever(f"\n{colorir('Trace', 'vermelho')}  {caminho_curto(pasta / 'traces')}/")
        escrever("  Resultado de cada correção, com os detalhes do acerto ou da falha.")
        if sessao.treino and tem_solucao(exercicio):
            escrever(f"\nSe quiser consultar a solução, digite {colorir('solucao', 'amarelo')}.")
            arquivo = pasta / "solucoes" / exercicio.nome / arquivos_esperados(exercicio)[0]
            if arquivo.is_file():
                escrever(f"  {caminho_curto(arquivo)}")
        if sessao.prazo is not None:
            segundos = max(0, int(sessao.prazo - time.time() + 0.999))
            fim = time.strftime("%d/%m/%Y às %H:%M:%S", time.localtime(sessao.prazo))
            escrever(f"\nA prova termina em {fim}.")
            escrever(f"Restam {colorir(formatar_tempo(segundos), 'verde')}.")
        else:
            tempo = formatar_tempo(int(time.monotonic() - sessao.inicio))
            escrever(f"\nTempo decorrido  {colorir(tempo, 'verde')}")

        escrever("\nAntes de enviar, teste a compilação na pasta do exercício.")
        escrever(f"  {colorir(comando_compilacao(exercicio), 'ciano')}")
        escrever("Envie os arquivos somente se o compilador terminar sem erros.")
        escrever(f"Digite {colorir('rendu', 'amarelo', destaque=True)} para abrir o terminal de entrega.")
        escrever("\nVolte a este terminal depois do envio.")
        escrever("\n" + colorir("Comandos", "ciano"))
        escrever(f"{colorir('status', 'amarelo')}: Progresso e tempo / "
                 f"{colorir('grademe', 'amarelo')}: Submeter exercício")
        escrever(f"{colorir('finish', 'amarelo')}: Encerrar")
        if sessao.treino:
            escrever(f"{colorir('dica', 'amarelo')}: Próxima dica / "
                     f"{colorir('solucao', 'amarelo')}: Resposta do exercício")
        escrever("Abrir terminal  " + " / ".join(
            f"{colorir(comando, 'amarelo')}: {pasta}/" for comando, pasta in PASTAS_TERMINAL.items()
        ))
    else:
        escrever(f"\nArquivos da sessão  {caminho_curto(pasta)}")
    escrever()


def avaliar(pasta, sessao, exercicio, entrega, tentativa, remoto, resultados):
    escrever("\nConfira se a compilação local terminou sem erros.")
    escrever("Confira se o commit com os arquivos foi enviado com git push.")
    escrever("Confira se estão na pasta correta e se você não esqueceu nenhum arquivo.")
    escrever("Se a entrega estiver incorreta, você receberá o mesmo exercício novamente.")
    resposta = ler_entrada("Tem certeza? [s/N] ", sessao.prazo)
    if resposta.lower() not in CONFIRMACOES:
        return

    limpar_terminal()
    escrever("Aguarde a conclusão da correção…", flush=True)
    inicio = time.monotonic()
    resultado = corrigir_enviado(remoto, exercicio, entrega)
    espera = max(0, ESPERA_CORRECAO - (time.monotonic() - inicio))
    if sessao.prazo is not None:
        espera = min(espera, max(0, sessao.prazo - time.time()))
    time.sleep(espera)
    if sessao.expirou:
        raise TempoEsgotado

    caminho = guardar_trace(
        pasta, exercicio, resultado, sessao.resolvidos, tentativa, com_dicas=sessao.treino
    )
    resultados[exercicio.nome] = resultado
    sessao.tentativas.append({
        "nivel": sessao.resolvidos + 1,
        "nome": exercicio.nome,
        "passou": resultado.passou,
    })
    if resultado.passou:
        nota_anterior = sessao.nota
        sessao.resolvidos += 1
        pontos = sessao.nota - nota_anterior
        if sessao.resolvidos == len(sessao.exercicios):
            sessao.encerramento = "completa"
        escrever(colorir(">>> Sucesso <<<", "verde"))
        if sessao.treino:
            escrever("Você concluiu o exercício com sucesso.")
        else:
            escrever(f"Você concluiu o exercício com sucesso e ganhou {pontos} pontos!")
    else:
        escrever(colorir(">>> Falha <<<", "vermelho"))
        escrever("Você não passou neste exercício.")
    escrever(f"Trace salvo em {caminho_curto(caminho)}")
    aviso = (
        "Pressione Enter para ir ao próximo exercício. "
        if resultado.passou and not sessao.encerramento else "Pressione Enter para continuar. "
    )
    ler_entrada(aviso, None if sessao.encerramento else sessao.prazo)


def mostrar_solucao(pasta, exercicio):
    copia = copiar_solucao(pasta, exercicio)
    fontes = obter_solucao(exercicio)
    if copia is None or fontes is None:
        escrever("Ainda não há solução para este exercício.")
        return
    escrever(f"\nSolução de {colorir(titulo_exercicio(exercicio.nome), 'amarelo')}")
    for nome in arquivos_esperados(exercicio):
        escrever(f"\n{colorir(nome, 'ciano')}\n")
        print(fontes[nome].rstrip("\n"))
    escrever(f"\nArquivos da solução em {caminho_curto(copia.parent)}/\n")


def mostrar_dica(exercicio, indice):
    pistas = dicas_para(exercicio)
    if indice >= len(pistas):
        escrever("Você já viu todas as dicas deste exercício.")
        return indice
    escrever(f"Dica {indice + 1} de {len(pistas)}  {pistas[indice]}")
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
    escrever(f"  {colorir(comando, 'ciano')}\n")


def jogar(pasta, sessao, remoto, *, com_solucoes=False):
    exercicio_preparado = None
    resultados = {}
    indice_dica = 0
    comandos = COMANDOS + COMANDOS_TREINO if sessao.treino else COMANDOS
    try:
        while not sessao.encerramento:
            if sessao.expirou:
                raise TempoEsgotado
            exercicio = BANCO_LINUX[sessao.exercicios[sessao.resolvidos]]
            if exercicio is not exercicio_preparado:
                _, entrega = preparar(
                    pasta, exercicio, treino=sessao.treino, com_solucoes=com_solucoes and sessao.treino
                )
                exercicio_preparado = exercicio
                indice_dica = 0

            tentativas = sum(t["nivel"] == sessao.resolvidos + 1 for t in sessao.tentativas)
            mostrar_status(pasta, sessao, exercicio, tentativas)
            while True:
                comando = ler_entrada(colorir("mergulho> ", "amarelo"), sessao.prazo).lower()
                if comando in {"dica", "solucao", "solução"} and not sessao.treino:
                    escrever("Dicas e soluções ficam disponíveis na revisão, após o exame.")
                    continue
                if comando in {"status", "grademe", "finish", "dica", "solucao", "solução"}:
                    break
                if comando in PASTAS_TERMINAL:
                    destino = pasta / PASTAS_TERMINAL[comando]
                    if abrir_terminal_pasta(destino, comando):
                        escrever(f"Terminal aberto em {caminho_curto(destino)}/")
                    else:
                        orientar_abertura_manual(destino)
                elif comando:
                    escrever("Comando desconhecido. Use " + ", ".join(nome for nome, _ in comandos) + ".")

            if comando == "grademe":
                avaliar(pasta, sessao, exercicio, entrega, tentativas, remoto, resultados)
            elif comando == "dica":
                indice_dica = mostrar_dica(exercicio, indice_dica)
                ler_entrada("Pressione Enter para voltar. ")
            elif comando in {"solucao", "solução"}:
                mostrar_solucao(pasta, exercicio)
                ler_entrada("Pressione Enter para voltar. ", sessao.prazo)
            elif comando == "finish":
                limpar_terminal()
                pergunta = "Encerrar o treino? [s/N] " if sessao.treino else "Encerrar a prova? [s/N] "
                resposta = ler_entrada(pergunta, sessao.prazo)
                if resposta.lower() in CONFIRMACOES:
                    sessao.encerramento = "manual"
    except TempoEsgotado:
        sessao.encerramento = "prazo"
    except (KeyboardInterrupt, EOFError):
        if not sessao.encerramento:
            sessao.encerramento = "manual"
    mostrar_resumo(pasta, sessao)
    if not sessao.treino and exercicio_preparado:
        atingidos = [BANCO_LINUX[nome] for nome in sessao.exercicios[:sessao.resolvidos + 1]]
        if com_solucoes:
            for exercicio in atingidos:
                copiar_solucao(pasta, exercicio)
            escrever(f"Soluções da revisão  {caminho_curto(pasta / 'solucoes')}/")
        if terminal_interativo() and sys.stdin.isatty():
            revisar(pasta, atingidos, resultados)


def revisar(pasta, exercicios, resultados):
    niveis = {str(nivel): exercicio for nivel, exercicio in enumerate(exercicios)}
    try:
        while escolha := ler_entrada("Revisão. Digite o nível do exercício ou Enter para sair. "):
            exercicio = niveis.get(escolha)
            if exercicio is None:
                escrever(f"Escolha um nível de 0 a {len(exercicios) - 1}.")
                continue
            escrever(f"\nRevisão de {titulo_exercicio(exercicio.nome)}")
            resultado = resultados.get(exercicio.nome)
            if resultado:
                escrever(resultado.texto())
            else:
                escrever("Nenhuma entrega corrigida neste exercício.")
            indice_dica = 0
            while comando := ler_entrada("Digite dica, solucao ou Enter para voltar. ").lower():
                if comando == "dica":
                    indice_dica = mostrar_dica(exercicio, indice_dica)
                elif comando in {"solucao", "solução"}:
                    mostrar_solucao(pasta, exercicio)
    except (EOFError, KeyboardInterrupt):
        return


def mostrar_resumo(pasta, sessao):
    limpar_terminal()
    escrever(f"{sessao.nome} · {sessao.estado()}\n")
    escrever("Resumo do desempenho")
    escrever(f"Modo escolhido  {sessao.nome}")
    if sessao.recorte:
        escrever(f"Conteúdo da prova  {rotulo_recorte(sessao.recorte)}")
    tempo = formatar_tempo(int(time.monotonic() - sessao.inicio))
    escrever(f"Tempo utilizado  {tempo}")
    progresso = f"{sessao.resolvidos}/{len(sessao.exercicios)}"
    escrever(f"Exercícios resolvidos  {colorir(progresso, 'verde')}")
    if not sessao.treino:
        escrever(f"Nota final  {colorir(f'{sessao.nota}/100', 'verde')}")
    erros = sum(not item["passou"] for item in sessao.tentativas)
    escrever(f"Tentativas  {len(sessao.tentativas)} · Falhas  {erros}\n")

    atingidos = min(sessao.resolvidos + 1, len(sessao.exercicios))
    for nivel, chave in enumerate(sessao.exercicios[:atingidos]):
        falhas = sum(item["nivel"] == nivel + 1 and not item["passou"] for item in sessao.tentativas)
        estado = "Resolvido" if nivel < sessao.resolvidos else "Pendente"
        escrever(f"  Nível {nivel}: {titulo_exercicio(chave)} · {estado} · Falhas {falhas}")
    escrever(f"\nArquivos da sessão  {caminho_curto(pasta)}\n")


MAPA_DIFICULDADE_CLI = {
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


def perguntar_opcao(opcoes):
    validas = {str(i) for i in range(1, len(opcoes) + 1)}
    for numero, (titulo, descricao) in enumerate(opcoes, 1):
        escrever(colorir(f"{numero}. {titulo}", "ciano"))
        escrever(f"   {descricao}\n")
    while True:
        opcao = ler_entrada(colorir("Sua escolha >>> ", "amarelo"))
        if opcao in validas:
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


def escolher_recorte():
    escrever("\nAté qual tema você quer praticar?\n")
    for codigo, titulo, _, _ in MODULOS_UNIFICADOS:
        if codigo in RECORTES_PROVA:
            escrever(f"  {int(codigo[1:]):2}. {titulo}")
    escrever("  14. Fora dos temas")
    escrever("  todos · Catálogo completo\n")
    while True:
        recorte = normalizar_recorte(ler_entrada(colorir("Conteúdo da prova >>> ", "amarelo")))
        if recorte:
            return recorte
        escrever("Digite de 0 a 13 para escolher um tema, 14 para Fora dos temas ou todos.")


def sortear_temas(temas, dificuldade=None):
    filtrados = []
    for titulo, nomes in temas:
        candidatos = tuple(n for n in nomes if not dificuldade or DIFICULDADES_UNIFICADAS.get(n) == dificuldade)
        if candidatos:
            filtrados.append((titulo, candidatos))
    if not filtrados:
        filtrados = list(temas)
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


def escolher_temas():
    escrever("\n" + colorir("Temas disponíveis", "ciano") + "\n")
    grupos = {"15": TEMAS["variados"]}
    grupos.update((str(int(codigo[1:]) + 1), item) for codigo, item in TEMAS.items() if codigo != "variados")
    for numero, (tema, _) in grupos.items():
        escrever(f"  {colorir(numero.rjust(2), 'verde')}. {tema}")
    escrever(f"\nSepare os números por vírgula, como {colorir('1, 4, 6', 'ciano')}.")
    escrever(f"Escolha até {LIMITE_TEMAS} temas diferentes.")
    while True:
        escolha = ler_entrada(colorir("Seus temas >>> ", "amarelo"))
        numeros = list(dict.fromkeys(numero.strip() for numero in escolha.split(",")))
        if not all(numero in grupos for numero in numeros):
            escrever("Use apenas números da lista, separados por vírgulas.")
        elif len(numeros) > LIMITE_TEMAS:
            escrever(f"Escolha até {LIMITE_TEMAS} temas diferentes por sessão.")
        else:
            return [grupos[numero] for numero in numeros]


def escolher_dificuldade():
    escrever("\n" + colorir("Escolha a dificuldade", "ciano") + "\n")
    opcao = perguntar_opcao((
        ("Fácil", "Exercícios introdutórios e diretos."),
        ("Médio", "Exercícios intermediários de strings, ponteiros e algoritmos."),
        ("Avançado", "Exercícios mais exigentes de recursão, memória e estruturas."),
    ))
    return {"1": "easy", "2": "medium", "3": "hard"}[opcao]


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


def escolher_filtros():
    def escolher(rotulo, opcoes):
        escrever(f"\n{rotulo}")
        escrever("  Enter · Todos")
        numeros = {}
        for numero, (codigo, titulo) in enumerate(opcoes, 1):
            numeros[str(numero)] = codigo
            escrever(f"  {numero:2}. {titulo}")
        while True:
            escolha = ler_entrada(colorir("Sua escolha >>> ", "amarelo"))
            if not escolha or escolha in numeros:
                return numeros.get(escolha)
            escrever("Digite um número da lista ou pressione Enter.")

    contexto = escolher("Contextos C00–C13", ((codigo, titulo) for codigo, (titulo, _) in CONTEXTOS_TREINO.items()))
    assunto = escolher("Assuntos", ((codigo, titulo) for codigo, (titulo, _) in ASSUNTOS_TREINO.items()
                                   if filtrar_treino(contexto, codigo)[1]))
    dificuldade = escolher("Dificuldades", ((codigo, ROTULO_DIFICULDADE[codigo])
                                             for codigo in ("easy", "medium", "hard")
                                             if filtrar_treino(contexto, assunto, codigo)[1]))
    if not any((contexto, assunto, dificuldade)):
        return TREINO_LIVRE[0], None
    return filtrar_treino(contexto, assunto, dificuldade)


def escolher_treino(valor, dificuldade=None):
    tema_resolvido = _resolver_tema(valor)
    if tema_resolvido:
        temas = [tema_resolvido]
    elif valor:
        resolvido = resolver_exercicio_linux(valor)
        return TREINO_LIVRE[0], [resolvido or valor]
    elif dificuldade:
        rotulo = ROTULO_DIFICULDADE[dificuldade]
        escrever(f"\nDificuldade escolhida  {colorir(rotulo, 'ciano')}")
        return f"Treino · {rotulo}", sortear_por_dificuldade(dificuldade)
    else:
        escrever("\n" + colorir("Como você quer treinar?", "ciano") + "\n")
        tipo = perguntar_opcao((
            ("Treino tradicional", "Dez exercícios de temas variados, do fácil ao avançado."),
            ("Escolher temas do Mergulho C", "Um módulo rende quatro exercícios. Com dois a cinco módulos, são dois por módulo."),
            ("Filtrar por dificuldade", "Dez exercícios filtrados por Fácil, Médio ou Avançado."),
            ("Filtrar por contexto e assunto", "Pratique por contexto C00–C13, assunto ou dificuldade."),
        ))
        if tipo == "1":
            return TREINO_LIVRE[0], None
        if tipo == "3":
            nivel = escolher_dificuldade()
            rotulo = ROTULO_DIFICULDADE[nivel]
            escrever(f"\nDificuldade escolhida  {colorir(rotulo, 'ciano')}")
            return f"Treino · {rotulo}", sortear_por_dificuldade(nivel)
        if tipo == "4":
            return escolher_filtros()
        temas = escolher_temas()

    titulo = ", ".join(tema for tema, _ in temas)
    if dificuldade:
        titulo = f"{titulo} ({ROTULO_DIFICULDADE[dificuldade]})"
    escrever(f"\nTemas escolhidos  {colorir(titulo, 'ciano')}")
    return f"Treino · {titulo}", sortear_temas(temas, dificuldade=dificuldade)


def main():
    parser = argparse.ArgumentParser(prog="exameshell", add_help=False)
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("--workspace", type=Path, metavar="PASTA", help="pasta para as provas (padrão: Documentos/Simulados)")
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument("--treino", nargs="?", const="", metavar="EXERCÍCIO")
    modo.add_argument("--exame", nargs="?", const="", metavar="TEMA")
    parser.add_argument("--dificuldade", metavar="NÍVEL", help="filtra o treino por facil, medio ou avancado")
    parser.add_argument("--contexto", metavar="C00–C13", help="seleciona um contexto de treino")
    parser.add_argument("--assunto", metavar="ASSUNTO", help="filtra por assunto, como ponteiros, listas ou recursao")
    parser.add_argument("--solucoes", action="store_true")
    parser.add_argument("--git", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.help:
        print("Uso: exameshell [--exame [TEMA] | --treino [TEMA OU EXERCÍCIO]] [--dificuldade facil|medio|avancado] [--solucoes] [--workspace PASTA]")
        print("Sem opções, escolha 1 para Exame ou 2 para Treino. Use os argumentos para abrir diretamente.")
        print("Use --exame 3 para praticar até o tema Dígitos e frações.")
        print("Use --exame 14 para exercícios fora dos temas ou --exame todos para o catálogo completo.")
        print("Use --treino [0..13, fora-dos-temas ou EXERCÍCIO] e opcionalmente --dificuldade.")
        print('Para abrir pelo título, use --treino "Buscar marcador".')
        print("Para combinar filtros de treino, use --contexto C01 --assunto ponteiros --dificuldade facil.")
        print("Use --solucoes para salvar soluções no treino ou depois do exame. As pastas ficam em Documentos/Simulados.")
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
            parser.exit(2, f"Dificuldade desconhecida: {args.dificuldade}. Use facil, medio ou avancado.\n")
    valor_treino = args.treino.strip() if args.treino else None
    treino_filtrado = None
    if args.contexto is not None or args.assunto is not None:
        if args.exame is not None or valor_treino:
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
    faltam = [nome for nome in ("gcc", "nm", "git") if not shutil.which(nome)]
    if faltam:
        parser.exit(1, f"Ferramentas ausentes: {', '.join(faltam)}. Instale as ferramentas indicadas.\n")

    raiz = (args.workspace or pasta_documentos() / "Simulados").expanduser().resolve()
    try:
        raiz.mkdir(parents=True, exist_ok=True)
        escrever(colorir(NOME_PROJETO, "ciano") + "\n")
        exame = args.exame is not None
        if not exame and args.treino is None and treino_filtrado is None:
            exame = perguntar_opcao((
                ("Exame", f"Simulação de {colorir('5 horas', 'verde')} com 10 exercícios e nota."),
                ("Treino", f"Pratique {colorir('sem limite de tempo', 'verde')}, com lista sorteada ou por temas."),
            )) == "1"
        if exame:
            recorte = recorte or escolher_recorte()
            perfil = PROVA_LOCAL
            _, minutos, _ = perfil
            duracao = f"{minutos // 60} horas" if minutos % 60 == 0 else f"{minutos} minutos"
            resumo = (f"A prova tem {duracao} e {PROVA_QUANTIDADE} exercícios sorteados.\n"
                      f"Conteúdo da prova  {rotulo_recorte(recorte)}")
        else:
            nome_treino, selecionados = treino_filtrado or escolher_treino(valor_treino, dificuldade=dificuldade_cli)
            perfil = TREINO_LIVRE if selecionados is None else None
            total = len(grupos_do_perfil(perfil)) if perfil else len(selecionados)
            quantidade = "1 exercício" if total == 1 else f"{total} exercícios"
            resumo = f"O treino tem {quantidade}, sem limite de tempo."
        escrever("\n" + colorir("Comandos da prova" if exame else "Comandos do treino", "ciano") + "\n")
        for comando, descricao in (COMANDOS if exame else COMANDOS + COMANDOS_TREINO):
            escrever(f"  {colorir(comando.ljust(9), 'amarelo')} {descricao}")
        escrever("\n" + EXEMPLO_GIT)
        escrever(colorir(resumo, "verde") + "\n")
        ler_entrada("Pressione Enter para começar. ")
        if perfil:
            pasta, sessao = criar_sorteada(raiz, perfil, recorte=recorte)
        else:
            pasta, sessao = criar(raiz, nome_treino, selecionados)
        remoto = iniciar_git(pasta)
        jogar(pasta, sessao, remoto, com_solucoes=args.solucoes)
    except (KeyboardInterrupt, EOFError):
        print("\nSimulador fechado.")
    except subprocess.CalledProcessError as erro:
        print("Não foi possível preparar o repositório Git da sessão.", file=sys.stderr)
        if erro.stderr:
            print(erro.stderr.decode(errors="replace").strip(), file=sys.stderr)
        raise SystemExit(1) from erro
    except OSError as erro:
        parser.exit(1, f"Não foi possível acessar os arquivos da prova. {erro}\n")
    escrever(CREDITO)


if __name__ == "__main__":
    main()
