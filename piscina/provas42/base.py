from dataclasses import replace
import re

from ..listas42.base import Lista42

VARIANTES = {nome + "_exam": nome for nome in ("ft_atoi", "ft_atoi_base", "ft_range", "ft_split")}


class Prova(Lista42):
    def f(self, nome, nivel, assuntos, pt, en, assinatura, teste, casos, corpo, **opcoes):
        real = VARIANTES.get(nome, nome)
        super().f(real, nivel, assuntos, pt, en, assinatura, teste, casos, corpo, **opcoes)
        if real != nome:
            self.exercicios[nome] = replace(self.exercicios.pop(real), nome=nome, arquivo_entrega=real + ".c")
            self.solucoes[nome] = self.solucoes.pop(real)
            self.niveis[nome] = self.niveis.pop(real)
            self.ordem[-1] = nome


def adaptar(nome, origem, exercicios, solucoes, *, permitidas=None):
    real = VARIANTES.get(nome, nome)
    ex = exercicios[origem]

    def renomear(texto):
        return re.sub(rf"\b{re.escape(origem)}\b", real, texto)

    return replace(ex, nome=nome, arquivo_entrega=real + ".c", pt=renomear(ex.pt), en=renomear(ex.en),
                   prototipo=renomear(ex.prototipo), corpo_teste=renomear(ex.corpo_teste),
                   permitidas=ex.permitidas if permitidas is None else permitidas), {
        real + ".c": renomear(solucoes[origem][ex.arquivo]),
    }


WRITE = {"permitidas": ("write",), "includes": "<unistd.h>"}
ALLOC = {"permitidas": ("malloc",), "includes": "<stdlib.h>"}

# Conversão usada nos programas que permitem apenas write.
NUMBERS = r"""
static unsigned long long read_number(const char *text)
{
    unsigned long long n = 0;

    while (*text >= '0' && *text <= '9')
    {
        n = n * 10 + (*text - '0');
        text++;
    }
    if (*text)
        return 0;
    return n;
}

static void print_number(unsigned long long n, unsigned int base)
{
    const char *digits = "0123456789abcdef";
    unsigned long long divisor = 1;

    while (n / divisor >= base)
        divisor *= base;
    while (divisor > 0)
    {
        write(1, &digits[(n / divisor) % base], 1);
        divisor /= base;
    }
}
"""
PRINT_NUMBER = NUMBERS[NUMBERS.index("static void print_number"):]


def programa(corpo, *, auxiliares=""):
    return '#include <unistd.h>\n\n' + auxiliares + '\nint main(int argc, char **argv)\n{\n' + corpo + '\n}\n'
