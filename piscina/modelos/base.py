"""Definições dos exercícios novos e seus arquivos de referência."""
from dataclasses import replace
import re
from textwrap import dedent, indent

from ..banco import Exercicio, caso, funcao, programa


class Lista:
    def __init__(self, codigo):
        self.codigo = codigo
        self.exercicios = {}
        self.titulos = {}
        self.niveis = {}
        self.assuntos = {}
        self.solucoes = {}

    def registrar(self, nome, titulo, nivel, assuntos, arquivos):
        self.titulos[nome] = titulo
        self.niveis[nome] = nivel
        self.assuntos[nome] = assuntos.split()
        self.solucoes[nome] = {
            arquivo: dedent(fonte).strip() + "\n" for arquivo, fonte in arquivos.items()
        }

    def funcao(self, nome, titulo, nivel, assuntos, pt, en, assinatura, teste, exemplos,
               corpo, *, permitidas=(), includes="", anexo=None, auxiliares=""):
        prototipo = assinatura.replace("@", nome)
        funcao(nome, pt, en, prototipo, teste.replace("@", nome), exemplos,
               permitidas=permitidas, anexo=anexo, banco=self.exercicios)
        cabecalhos = [f"#include {h}" for h in includes.split()]
        if anexo:
            cabecalhos.append(f'#include "{anexo[0]}"')
        prefixo = "\n".join(cabecalhos) + "\n\n" if cabecalhos else ""
        if auxiliares:
            prefixo += dedent(auxiliares).strip() + "\n\n"
        fonte = f"{prefixo}{prototipo}\n{{\n{indent(dedent(corpo).strip(), '    ')}\n}}"
        self.registrar(nome, titulo, nivel, assuntos, {f"{nome}.c": fonte})

    def programa(self, nome, titulo, nivel, assuntos, pt, en, exemplos, fonte, *, permitidas=("write",)):
        programa(nome, pt, en, exemplos, permitidas=permitidas, banco=self.exercicios)
        self.registrar(nome, titulo, nivel, assuntos, {f"{nome}.c": fonte})

    def cabecalho(self, nome, titulo, nivel, assuntos, pt, en, driver, exemplos, fonte):
        self.exercicios[nome] = Exercicio(
            nome, pt, en, (), tuple(caso(*exemplo) for exemplo in exemplos),
            corpo_teste=dedent(driver).strip() + "\n", varios_arquivos=True, obrigatorios=(nome,),
        )
        self.registrar(nome, titulo, nivel, assuntos, {nome: fonte})

    def variacao(self, original, nome, titulo, pt, en, exemplos, *, mudancas=(), nivel=None, assuntos=None):
        ex = self.exercicios[original]

        def nome_novo(texto):
            return re.sub(rf"\b{re.escape(original)}\b", nome, texto)

        arquivos = {}
        for arquivo, fonte in self.solucoes[original].items():
            fonte = nome_novo(fonte)
            for anterior, novo in mudancas:
                if anterior not in fonte:
                    raise ValueError(f"Trecho ausente na variante {nome}: {anterior!r}")
                fonte = fonte.replace(anterior, novo)
            arquivos[nome_novo(arquivo)] = fonte
        self.exercicios[nome] = replace(
            ex, nome=nome, pt=pt, en=en, casos=tuple(caso(*exemplo) for exemplo in exemplos),
            prototipo=nome_novo(ex.prototipo), corpo_teste=nome_novo(ex.corpo_teste),
            obrigatorios=tuple(nome_novo(arquivo) for arquivo in ex.obrigatorios),
        )
        self.registrar(nome, titulo, nivel or self.niveis[original],
                       assuntos or " ".join(self.assuntos[original]), arquivos)
