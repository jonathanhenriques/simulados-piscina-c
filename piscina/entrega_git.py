"""Entrega pelo Git, com um remoto local por sessão."""
import os
import subprocess
import tempfile
from dataclasses import replace
from pathlib import Path

from .corretor import LIMITE_BYTES, Resultado, corrigir


def executar_git(pasta, *args, verificar=True):
    ambiente = {nome: valor for nome, valor in os.environ.items() if not nome.startswith("GIT_")}
    return subprocess.run(
        ["git", "-C", str(pasta), *args], env=ambiente, capture_output=True, check=verificar,
    )


def iniciar_git(pasta):
    remoto = pasta / ".entregas.git"
    rendu = pasta / "rendu"
    executar_git(pasta, "init", "--bare", "--initial-branch=main", str(remoto))
    executar_git(rendu, "init", "--initial-branch=main")
    executar_git(rendu, "remote", "add", "origin", remoto.as_uri())
    configuracao = {
        "branch.main.remote": "origin",
        "branch.main.merge": "refs/heads/main",
        "branch.main.pushRemote": "origin",
        "push.default": "simple",
    }
    for chave, valor in configuracao.items():
        executar_git(rendu, "config", "--local", chave, valor)
    for chave, padrao in (("user.name", "Aluno"), ("user.email", "aluno@exemplo.invalid")):
        identidade = executar_git(rendu, "config", "--get", chave, verificar=False)
        if identidade.returncode == 1:
            executar_git(rendu, "config", "--local", chave, padrao)
    return remoto


def corrigir_enviado(remoto, exercicio, entrega):
    try:
        enviado = executar_git(remoto, "rev-parse", "--verify", "--quiet", "refs/heads/main", verificar=False)
        if enviado.returncode == 1:
            return Resultado(
                False, "Nenhuma entrega enviada pelo Git.",
                f"O remoto da sessão ainda não recebeu um commit para {exercicio.nome}.",
                conta_como_erro=False,
                dicas=(f"Entre em {entrega.parent}, faça o commit da entrega e execute git push.",),
            )
        enviado.check_returncode()
        commit = enviado.stdout.decode("ascii").strip()
        arvore = executar_git(remoto, "ls-tree", "-r", "-l", "-z", commit, "--", f"{exercicio.nome}/")
        alterados = []
        with tempfile.TemporaryDirectory(prefix="piscina-envio-") as temporaria:
            pasta = Path(temporaria)
            for item in arvore.stdout.split(b"\0")[:-1]:
                metadados, nome_git = item.split(b"\t", 1)
                modo, tipo, objeto, tamanho = metadados.split()
                caminho = Path(os.fsdecode(nome_git))
                if modo not in (b"100644", b"100755") or tipo != b"blob" or caminho.parent != Path(exercicio.nome):
                    continue
                esperado = caminho.suffix in (".c", ".h") if exercicio.varios_arquivos else caminho.name == exercicio.arquivo
                if not esperado:
                    continue
                if int(tamanho) > LIMITE_BYTES:
                    return Resultado(
                        False, "Arquivo de entrega muito grande.",
                        f"{entrega / caminho.name} excede 1 MiB no commit {commit[:12]}.",
                    )
                dados = executar_git(remoto, "cat-file", "blob", objeto.decode("ascii")).stdout
                (pasta / caminho.name).write_bytes(dados)
                local = entrega / caminho.name
                if local.is_file() and not local.is_symlink():
                    try:
                        with local.open("rb") as fonte:
                            if fonte.read(len(dados) + 1) != dados:
                                alterados.append(caminho.name)
                    except OSError:
                        # A cópia enviada continua disponível para a correção.
                        pass
            resultado = corrigir(exercicio, pasta, caminho_exibido=entrega)
    except subprocess.CalledProcessError as erro:
        detalhe = erro.stderr.decode(errors="replace").strip()
        return Resultado(False, "Não foi possível ler a entrega enviada pelo Git.", detalhe, conta_como_erro=False)
    dicas = resultado.dicas
    if alterados:
        nomes = ", ".join(alterados)
        dicas += (
            f"A versão local de {nomes} difere do commit enviado. "
            "Se quiser corrigir a versão local, faça um novo commit e git push.",
        )
    if not dicas and not resultado.passou:
        dicas = ("Consulte o enunciado e repita o teste com os arquivos do commit enviado.",)
    return replace(resultado, detalhe=f"Commit corrigido  {commit[:12]}\n\n{resultado.detalhe}", dicas=dicas)
