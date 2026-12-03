"""Exercícios de autoria do Mergulho C para praticar a saída de texto."""
from .banco import Exercicio, caso, funcao, programa


def desenho(nome, pt, en, exemplos):
    funcao(nome, pt, en, f"void {nome}(unsigned int n)",
           f"{nome}((unsigned int)atoi(argv[1]));", exemplos, permitidas=("write",))


programa(
    "beacon_line",
    "Escreva [!], um espaço e a palavra ativo, tudo na mesma linha. Termine com uma quebra de linha.",
    "Print [!], a space, and the word ativo on a single line. End with a newline.",
    [((), "[!] ativo\n")],
)
desenho(
    "draw_meter",
    "Imprima um medidor entre colchetes com n marcas |. Com zero, imprima []. Termine com uma quebra.",
    "Print a meter with n pipe marks inside square brackets. For zero, print []. End with a newline.",
    [(("3",), "[|||]\n"), (("0",), "[]\n"), (("1",), "[|]\n"), (("8",), "[||||||||]\n")],
)
desenho(
    "mark_spacing",
    "Imprima n caracteres x, separados por uma barra /. Termine com uma quebra. Com zero, escreva só a quebra.",
    "Print n x characters with a slash between each pair. End with a newline. For zero, print only the newline.",
    [(("3",), "x/x/x\n"), (("1",), "x\n"), (("0",), "\n"), (("5",), "x/x/x/x/x\n")],
)
desenho(
    "draw_bridge",
    "Imprima uma ponte de n caracteres. Use + nas pontas e = no interior. Com n igual a 1, escreva um único +. Com zero, deixe a linha vazia. Termine com uma quebra.",
    "Print a bridge of n characters. Use + at the ends and = inside. For n equal to 1, print a single +. For zero, leave the line empty. End with a newline.",
    [(("5",), "+===+\n"), (("2",), "++\n"), (("1",), "+\n"), (("0",), "\n")],
)
desenho(
    "lamp_cycle",
    "Escreva n letras repetindo a sequência r, v, a. A saída começa por r e termina com uma quebra. Para zero, escreva só a quebra.",
    "Print n letters by cycling through r, v, a. Start with r and end with a newline. For zero, print only the newline.",
    [(("5",), "rvarv\n"), (("3",), "rva\n"), (("0",), "\n"), (("7",), "rvarvar\n")],
)
desenho(
    "print_tally",
    "Escreva n marcas de contagem. A primeira tem o caractere |. A cada quinta marca, use /; nas demais, use |. Termine com uma quebra, inclusive para zero.",
    "Print n tally marks. Start with |. Use / on every fifth mark and | elsewhere. End with a newline, including for zero.",
    [(("7",), "||||/||\n"), (("4",), "||||\n"), (("0",), "\n"), (("10",), "||||/||||/\n")],
)
desenho(
    "print_double_band",
    "Escreva duas linhas. A primeira tem n pontos, a segunda tem n traços. Termine ambas com uma quebra de linha.",
    "Print two lines. The first has n dots and the second has n dashes. End each line with a newline.",
    [(("4",), "....\n----\n"), (("1",), ".\n-\n"), (("0",), "\n\n")],
)
desenho(
    "print_gate",
    "Escreva n sinais >, depois um | e finalmente n sinais <. Termine com uma quebra de linha.",
    "Print n > signs, then a |, then n < signs. End with a newline.",
    [(("2",), ">>|<<\n"), (("0",), "|\n"), (("1",), ">|<\n")],
)
desenho(
    "countdown_marks",
    "Escreva n linhas de pontos. A primeira tem n pontos, e cada linha seguinte tem um a menos, até chegar a uma linha de um ponto. Para zero, a saída fica vazia.",
    "Print n lines of dots. The first has n dots, and each following line has one fewer, down to a single dot. For zero, print nothing.",
    [(("3",), "...\n..\n.\n"), (("1",), ".\n"), (("0",), "")],
)

BANCO_CABECALHOS = {
    "sensor_band.h": Exercicio(
        "sensor_band.h",
        "Entregue um cabeçalho que defina SENSOR_LOW como 3, SENSOR_HIGH como 9 e a macro SENSOR_IN_BAND(valor). "
        "A macro deve valer 1 para leituras de 3 a 9, incluindo os limites, e 0 fora da faixa. "
        "Os testes usam valores inteiros sem efeitos colaterais.",
        "Submit a header defining SENSOR_LOW as 3, SENSOR_HIGH as 9, and the macro SENSOR_IN_BAND(value). "
        "The macro must produce 1 for readings from 3 to 9 inclusive and 0 elsewhere. "
        "Tests use integer values without side effects.",
        (),
        tuple(caso((str(leitura),), resultado) for leitura, resultado in (
            (3, "3 9 1\n"), (9, "3 9 1\n"), (2, "3 9 0\n"), (10, "3 9 0\n"), (-4, "3 9 0\n"),
        )),
        corpo_teste=(
            '#include "sensor_band.h"\n'
            '#include <stdio.h>\n'
            '#include <stdlib.h>\n'
            'int main(int argc, char **argv) {\n'
            '    (void)argc;\n'
            '    printf("%d %d %d\\n", SENSOR_LOW, SENSOR_HIGH, SENSOR_IN_BAND(atoi(argv[1])));\n'
            '    return 0;\n'
            '}\n'
        ),
        varios_arquivos=True,
        obrigatorios=("sensor_band.h",),
    ),
}
