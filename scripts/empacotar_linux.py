#!/usr/bin/env python3
"""Monta o pacote portátil a partir das ferramentas instaladas no host de build."""
import argparse
import os
import platform
import shlex
import shutil
import subprocess
import sys
import sysconfig
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote


RAIZ = Path(__file__).resolve().parents[1]
ALVO = "x86_64-linux-gnu"
NOME_PACOTE = "mergulho-c-linux-x86_64"
BINUTILS = ("as", "ld", "nm", "ar", "ranlib", "objcopy", "objdump", "readelf", "strip")
PACOTES_C = ("libc6-dev", "linux-libc-dev")


def consultar(*comando):
    return subprocess.check_output(comando, text=True, env={**os.environ, "LC_ALL": "C"}).strip()


def caminho_comando(nome):
    origem = shutil.which(nome)
    if origem is None:
        raise ValueError(f"Ferramenta ausente na máquina de build: {nome}")
    return Path(origem).resolve(strict=True)


def copiar(origem, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(origem, destino)


def copiar_sysroot(runtime):
    for pacote in PACOTES_C:
        for linha in consultar("dpkg-query", "-L", pacote).splitlines():
            origem = Path(linha)
            cabecalho = origem.is_relative_to("/usr/include")
            biblioteca = origem.parent == Path(f"/usr/lib/{ALVO}") and origem.suffix in {".o", ".a"}
            if (cabecalho or biblioteca) and origem.is_file():
                copiar(origem, runtime / "sysroot" / origem.relative_to("/"))


def biblioteca_elf(executavel):
    for linha in consultar("ldd", str(executavel)).splitlines():
        campos = linha.split()
        if "not found" in linha:
            raise ValueError(f"Dependência ausente para {executavel}: {linha.strip()}")
        if len(campos) >= 3 and campos[1] == "=>" and campos[2].startswith("/"):
            yield campos[0], Path(campos[2]).resolve(strict=True)
        elif campos and campos[0].startswith("/"):
            caminho = Path(campos[0])
            yield caminho.name, caminho.resolve(strict=True)


def montar_runtime(runtime):
    gcc = caminho_comando("gcc")
    if consultar(str(gcc), "-dumpmachine") != ALVO:
        raise ValueError(f"O compilador de build deve ter o alvo {ALVO}.")
    libgcc = Path(consultar(str(gcc), "-print-libgcc-file-name")).resolve(strict=True)
    arquivos_gcc = ("crtbegin.o", "crtbeginS.o", "crtbeginT.o", "crtend.o", "crtendS.o",
                   "libgcc.a", "libgcc_eh.a")
    for nome in arquivos_gcc:
        copiar(libgcc.parent / nome, runtime / "gcc" / nome)
    shutil.copytree(libgcc.parent / "include", runtime / "gcc" / "include")
    copiar_sysroot(runtime)

    python = Path(sys.executable).resolve(strict=True)
    stdlib = Path(sysconfig.get_path("stdlib")).resolve(strict=True)
    destino_stdlib = runtime / "python" / "lib" / stdlib.name
    shutil.copytree(stdlib, destino_stdlib,
                    ignore=shutil.ignore_patterns("__pycache__", "site-packages", "dist-packages", "test"))
    shutil.copytree("/usr/share/git-core/templates", runtime / "git-templates")
    locale = Path("/usr/lib/locale/C.utf8")
    shutil.copytree(locale, runtime / "locale" / locale.name)

    executaveis = {nome: caminho_comando(nome) for nome in (*BINUTILS, "bash", "git")}
    executaveis.update(gcc=gcc, python3=python)
    for nome in ("cc1", "collect2"):
        executaveis[nome] = Path(consultar(str(gcc), f"-print-prog-name={nome}")).resolve(strict=True)
    for nome, origem in executaveis.items():
        copiar(origem, runtime / "elf" / nome)

    bibliotecas = {}
    extensoes = list((stdlib / "lib-dynload").glob("*.so"))
    for executavel in (*executaveis.values(), *extensoes):
        for nome, origem in biblioteca_elf(executavel):
            anterior = bibliotecas.setdefault(nome, origem)
            if anterior != origem:
                raise ValueError(f"Bibliotecas incompatíveis com o mesmo nome: {nome}")
    for nome, origem in bibliotecas.items():
        copiar(origem, runtime / "lib" / nome)
    if not (runtime / "lib" / "ld-linux-x86-64.so.2").is_file():
        raise ValueError("O carregador glibc x86-64 não foi localizado.")

    wrapper = runtime / "bin" / "ferramenta"
    copiar(RAIZ / "scripts/linux-portatil/ferramenta", wrapper)
    wrapper.chmod(0o755)
    for nome in (*executaveis, "cc", "git-receive-pack", "git-upload-pack"):
        (wrapper.parent / nome).symlink_to(wrapper.name)

    origens = {*executaveis.values(), *bibliotecas.values(), libgcc, locale / "LC_CTYPE",
               stdlib / "os.py", *extensoes, stdlib / "argparse.py"}
    return origens


def copiar_licencas(pasta, origens):
    pacotes = set(PACOTES_C)
    proprietarios = consultar("dpkg-query", "-S", *map(str, sorted(origens))).splitlines()
    for linha in proprietarios:
        pacotes.update(linha.split(": ", 1)[0].split(", "))
    linhas = ["Componentes do sistema Ubuntu usados na montagem", ""]
    licencas = pasta / "licencas"
    shutil.copytree("/usr/share/common-licenses", licencas / "licencas-comuns", symlinks=True)
    campos = "${binary:Package}\\t${Version}\\t${source:Package}\\t${source:Version}\\n"
    for pacote in sorted(pacotes):
        nome, versao, fonte, versao_fonte = consultar("dpkg-query", "-W", "-f", campos, pacote).split("\t")
        copiar(Path("/usr/share/doc") / nome.split(":")[0] / "copyright",
               licencas / f"{nome.split(':')[0]}.txt")
        url = f"https://launchpad.net/ubuntu/+source/{quote(fonte)}/{quote(versao_fonte, safe='')}"
        linhas.extend((f"{nome} {versao}", f"Fonte  {url}", ""))
    (licencas / "ORIGEM.txt").write_text("\n".join(linhas), encoding="utf-8")


def montar_pacote(pasta):
    origens = montar_runtime(pasta / "runtime")
    copiar_licencas(pasta, origens)
    atalho = pasta / "exameshell"
    copiar(RAIZ / "scripts/linux-portatil/exameshell", atalho)
    atalho.chmod(0o755)
    copiar(RAIZ / "scripts/linux-portatil/COMECE-AQUI.txt", pasta / "COMECE-AQUI.txt")
    copiar(RAIZ / "scripts/linux-portatil/LEIA-ME.txt", pasta / "docs/LINUX-PORTATIL.txt")
    for nome in ("LICENSE", "NOTICE", "docs/EXERCICIOS-LINUX.md", "docs/GUIA.md", "web/quick-solutions.json"):
        copiar(RAIZ / nome, pasta / nome)
    shutil.copytree(RAIZ / "piscina", pasta / "piscina",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("saida", type=Path, help="arquivo .tar.gz de destino")
    args = parser.parse_args()
    if sys.platform != "linux" or platform.machine() != "x86_64" or sys.version_info < (3, 10):
        parser.error("Use um host Linux x86-64 com Python 3.10 ou mais recente.")
    if not args.saida.name.endswith(".tar.gz"):
        parser.error("Indique um arquivo com extensão .tar.gz.")
    args.saida.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.saida.parent) as diretorio:
        trabalho = Path(diretorio)
        pasta = trabalho / NOME_PACOTE
        try:
            montar_pacote(pasta)
            arquivo = trabalho / args.saida.name
            with tarfile.open(arquivo, "w:gz", compresslevel=6) as pacote:
                pacote.add(pasta, arcname=pasta.name)
            arquivo.replace(args.saida)
        except (OSError, ValueError, subprocess.CalledProcessError) as erro:
            if isinstance(erro, subprocess.CalledProcessError):
                parser.exit(1, f"Falha ao executar {shlex.join(erro.cmd)}.\n")
            parser.exit(1, f"Falha ao montar o pacote. {erro}\n")
    print(f"{args.saida.resolve()} ({args.saida.stat().st_size / 1024 ** 2:.1f} MiB)")


if __name__ == "__main__":
    main()
