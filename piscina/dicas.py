"""Pistas de treino, da abordagem geral ao próximo passo."""

PISTAS = {
    "beacon_line": (
        ("Conte os caracteres da linha, incluindo o espaço.", "Count the characters on the line, including the space."),
        ("Inclua a quebra final na quantidade que você passa a write.", "Include the final newline in the byte count passed to write."),
    ),
    "draw_meter": (
        ("Imagine o medidor quando n é zero.", "Picture the meter when n equals zero."),
        ("Escreva os colchetes fora do laço que imprime as marcas.", "Write the brackets outside the loop that prints the marks."),
    ),
    "draw_bridge": (
        ("Compare as saídas de largura zero, um e dois.", "Compare the results for widths zero, one, and two."),
        ("Para larguras a partir de dois, reserve as duas pontas e preencha o restante com =.", "For widths of two or more, reserve the endpoints and fill the inside with =."),
    ),
    "mark_spacing": (
        ("Uma sequência de n marcas tem quantas barras?", "How many slashes belong between n marks?"),
        ("Depois de cada marca, escreva a barra apenas se ainda restar outra marca.", "After each mark, write a slash only if another mark remains."),
    ),
    "lamp_cycle": (
        ("Anote as primeiras seis posições e observe onde o padrão recomeça.", "Write down the first six positions and look for where the pattern restarts."),
        ("O resto da divisão do índice por 3 pode escolher a letra.", "The index modulo 3 can select the letter."),
    ),
    "print_tally": (
        ("Marque no papel as posições que precisam de barra.", "Mark the positions that should contain a slash."),
        ("Se a contagem começa em um, a barra aparece quando o resto por cinco é zero.", "When counting from one, a slash belongs where the remainder modulo five is zero."),
    ),
    "draw_stairs": (
        ("Defina quantos asteriscos pertencem a cada linha.", "Determine how many asterisks each line needs."),
        ("Use um laço para as linhas e outro para produzir os asteriscos de cada linha.", "Use one loop for the rows and one for their asterisks."),
    ),
    "three_line_bars": (
        ("Escreva no papel as três linhas com suas quebras.", "Write down the three lines with their line breaks."),
        ("Conte os caracteres da saída inteira antes de chamar write.", "Count the characters in the entire output before calling write."),
    ),
    "count_words": (
        ("Observe em que ponto uma palavra nova começa.", "Look at where a new word begins."),
        ("Guarde se a posição anterior fazia parte de uma palavra.", "Track whether the previous position belonged to a word."),
    ),
    "spot_marker": (
        ("Antes de ler o texto, confira quantos argumentos chegaram.", "Before reading the string, check how many arguments arrived."),
        ("A busca pode parar quando achar @, chegar a : ou atingir o fim da string.", "The search can stop at @, at :, or at the end of the string."),
    ),
    "print_locker_labels": (
        ("Desenhe os espaços esperados para zero, um e dois armários.", "Sketch the spaces for zero, one, and two lockers."),
        ("Como n vai até 9, some o índice do armário a '0' para obter um caractere.", "Since n is at most 9, add the locker number to '0' to get a character."),
    ),
    "sequence_deltas": (
        ("Ao atualizar v[1], quem ainda precisa do valor antigo dessa posição?", "When updating v[1], who still needs its original value?"),
        ("Comece pela última posição para preservar o valor de cada vizinho à esquerda.", "Start at the last position to preserve the original value of each left neighbor."),
    ),
    "stream_crlf_to_lf": (
        ("Você precisa ver o byte seguinte para decidir o que fazer com um CR.", "You need to see the next byte to decide what to do with a CR."),
        ("Guarde se ficou um CR pendente e trate também o fim da entrada com um pendente.", "Track a pending CR, including when input ends before another byte arrives."),
    ),
    "tree_even_depth_sum": (
        ("A raiz está na profundidade zero. Observe o que muda ao descer um nível.", "The root has depth zero. Notice what changes when you go down one level."),
        ("Passe um indicador de paridade nas chamadas recursivas e inverta-o para cada filho.", "Pass a parity flag to recursive calls and flip it for each child."),
    ),
}


def dicas_para(exercicio, idioma="pt"):
    pistas = PISTAS.get(exercicio.nome)
    if pistas is None:
        if exercicio.prototipo:
            primeira = (
                "Leia o protótipo. Identifique o que entra, o que muda por meio de ponteiros e o que deve ser retornado.",
                "Read the prototype. Identify the inputs, what pointers let you update, and what you must return.",
            )
        elif any(caso.stdin is not None for caso in exercicio.casos):
            primeira = (
                "Escolha uma entrada curta e anote como o programa deve reagir ao chegar ao fim da entrada padrão.",
                "Choose a short input and write down what should happen at the end of standard input.",
            )
        elif any(caso.entrada for caso in exercicio.casos):
            primeira = (
                "Conte os argumentos esperados. Em main, argc inclui o nome do programa e os dados começam em argv[1].",
                "Count the required arguments. In main, argc includes the program name and data starts at argv[1].",
            )
        else:
            primeira = (
                "Marque no enunciado o que deve aparecer, em que ordem e em qual arquivo você vai implementar.",
                "Mark what should appear, in what order, and in which file you should implement it.",
            )
        pistas = (primeira, (
            "Simule um exemplo curto no papel. Anote o que muda a cada passo e a condição que encerra o processo.",
            "Work through a short example on paper. Note what changes on each step and what makes the process stop.",
        ))
    return tuple(pista[0 if idioma == "pt" else 1] for pista in pistas)
