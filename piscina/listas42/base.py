"""Registro de enunciados próprios com os contratos das listas públicas da 42."""
from dataclasses import replace
from textwrap import dedent

from ..modelos.base import Lista


class Lista42(Lista):
    def __init__(self, codigo):
        super().__init__(codigo)
        self.ordem = []

    def registrar(self, nome, titulo, nivel, assuntos, arquivos):
        super().registrar(nome, titulo, nivel, assuntos, arquivos)
        self.ordem.append(nome)

    def f(self, nome, nivel, assuntos, pt, en, assinatura, teste, casos, corpo, *,
          preludio="", arquivos=None, **opcoes):
        self.funcao(nome, nome, nivel, assuntos, pt, en, assinatura, teste, casos, corpo, **opcoes)
        if arquivos:
            self.solucoes[nome].update({arq: dedent(texto).strip() + "\n" for arq, texto in arquivos.items()})
        self.exercicios[nome] = replace(
            self.exercicios[nome], preludio=preludio,
            varios_arquivos=bool(arquivos), obrigatorios=tuple(self.solucoes[nome]) if arquivos else (),
        )

    def h(self, nome, nivel, pt, en, driver, casos, fonte):
        self.cabecalho(nome, nome, nivel, "headers", pt, en, driver, casos, fonte)

    def p(self, nome, nivel, assuntos, pt, en, casos, fonte, *, permitidas=("write",)):
        self.programa(nome, nome, nivel, assuntos, pt, en, casos, fonte, permitidas=permitidas)

    def repetido(self, nome):
        self.ordem.append(nome)
