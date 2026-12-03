"""Pistas de treino, da abordagem geral ao próximo passo."""

PISTAS = {
    "ft_putchar": (
        ("Veja quais informações a chamada a write precisa receber.", "Identify the information that write needs."),
        ("Use o endereço de c como início dos dados a escrever. A quantidade é um byte.", "Use the address of c as the start of the data to write. The length is one byte."),
    ),
    "ft_print_alphabet": (
        ("Depois de 'a', qual é a próxima letra que deve aparecer?", "After 'a', which letter should appear next?"),
        ("Avance dois caracteres por vez. Confira se 'z' entra na sequência.", "Advance two characters at a time. Check whether 'z' is in the sequence."),
    ),
    "ft_print_reverse_alphabet": (
        ("Considere de onde deve partir e onde deve parar.", "Consider where you should start and stop."),
        ("Comece em 'Z' e diminua o caractere até imprimir 'A'.", "Start at 'Z' and decrement the character until you print 'A'."),
    ),
    "ft_print_numbers": (
        ("Compare um número inteiro com o caractere que o representa.", "Compare an integer with the character that represents it."),
        ("Os caracteres de '0' a '9' são consecutivos. Avance de dois em dois para visitar os pares.", "The characters from '0' to '9' are consecutive. Take steps of two to visit the even digits."),
    ),
    "ft_is_negative": (
        ("Em qual dos dois casos o zero entra?", "Which of the two cases includes zero?"),
        ("Teste se n é estritamente menor que zero.", "Test whether n is strictly less than zero."),
    ),
    "ft_print_comb": (
        ("Escreva as três primeiras combinações no papel. Qual dígito muda primeiro?", "Write down the first three combinations. Which digit changes first?"),
        ("Cada dígito começa acima do anterior. Confira onde entra o último separador.", "Each digit starts above the previous one. Check where the last separator belongs."),
    ),
    "ft_print_comb2": (
        ("Pense em dois números de 0 a 99 antes de pensar na impressão.", "Think of two numbers from 0 to 99 before thinking about printing."),
        ("Divisão e resto por 10 separam a dezena da unidade. Imprima as duas, mesmo abaixo de 10.", "Division and remainder by 10 split tens from units. Print both, even below 10."),
    ),
    "ft_putnbr": (
        ("Teste mentalmente zero, um número negativo e o menor inteiro.", "Consider zero, a negative number, and the smallest integer."),
        ("Divisão e resto por 10 ajudam a separar os dígitos. Pense no tipo antes de trocar o sinal.", "Division and remainder by 10 help separate digits. Consider the type before changing the sign."),
    ),
    "ft_print_combn": (
        ("Comece pela menor sequência crescente com n dígitos.", "Start with the smallest increasing sequence of n digits."),
        ("Quando um dígito chega ao limite, avance o anterior e refaça o trecho à direita.", "When a digit reaches its limit, advance the previous one and rebuild the suffix."),
    ),
    "ft_ft": (
        ("O parâmetro contém um endereço.", "The parameter holds an address."),
        ("Siga o endereço uma vez para alterar o inteiro indicado.", "Follow the address once to change the referenced integer."),
    ),
    "ft_ultimate_ft": (
        ("Parta do tipo do parâmetro e conte os níveis até int.", "Start with the parameter type and count the levels down to int."),
        ("Cada operador * remove um nível de indireção.", "Each * operator removes one level of indirection."),
    ),
    "ft_swap": (
        ("Qual valor original será perdido na primeira atribuição?", "Which original value will be lost in the first assignment?"),
        ("Guarde esse valor em uma variável temporária e altere os inteiros apontados.", "Save that value in a temporary variable and update the referenced integers."),
    ),
    "ft_div_mod": (
        ("Experimente separar 42 em dezenas e unidades.", "Try separating 42 into tens and units."),
        ("Divisão inteira e resto por 10 dão os valores que você grava nos dois endereços.", "Integer division and remainder by 10 give the values to write at the two addresses."),
    ),
    "ft_ultimate_div_mod": (
        ("Os dois resultados dependem dos valores originais.", "Both results depend on the original values."),
        ("Calcule quociente e resto antes de modificar os inteiros apontados.", "Calculate the quotient and remainder before changing the referenced integers."),
    ),
    "ft_strlen": (
        ("Qual byte indica que a string acabou?", "Which byte marks the end of the string?"),
        ("Conte apenas os caracteres lidos antes de '\\0'.", "Count only the characters read before '\\0'."),
    ),
    "ft_putstr": (
        ("Imagine como ficam as barras com uma string vazia.", "Imagine how the bars look with an empty string."),
        ("A barra inicial e a final ficam fora do percurso pelos caracteres da string.", "The opening and closing bars are written outside the traversal of the string."),
    ),
    "ft_rev_int_tab": (
        ("Num vetor de cinco elementos, marque onde começa a metade que será invertida.", "In an array of five elements, mark where the half to reverse begins."),
        ("Comece com um índice em n/2 e outro em n - 1. Troque os valores e aproxime os índices.", "Start one index at n/2 and the other at n - 1. Swap the values and move the indices toward each other."),
    ),
    "ft_sort_int_tab": (
        ("Que número deve ocupar a primeira posição depois de ordenar?", "Which number belongs in the first position after sorting?"),
        ("Encontre o maior no trecho que falta ordenar, troque com o início desse trecho e avance.", "Find the largest element in the unsorted part, swap it into the first position, and advance."),
    ),
    "ft_strcpy": (
        ("Distinga as letras minúsculas dos caracteres que você deve preservar.", "Distinguish lowercase letters from characters you should preserve."),
        ("Converta cada minúscula ao copiar, termine destino e retorne o endereço inicial.", "Convert each lowercase letter while copying, terminate the destination, and return its initial address."),
    ),
    "ft_strncpy": (
        ("Compare os resultados para uma origem com dois caracteres e larguras de 5 e 1.", "Compare the results for a two-character source and widths of 5 and 1."),
        ("Se a origem acabar antes da largura, preencha com pontos e termine na posição largura.", "If the source ends before the width, pad with dots and terminate at the width."),
    ),
    "ft_str_is_alpha": (
        ("Separe os caracteres aceitos em dois intervalos de letras e um caractere isolado.", "Split the accepted characters into two letter ranges and one standalone character."),
        ("Confira texto vazio antes de percorrer a string. Um único byte inválido já decide o retorno.", "Check empty input before walking the string. A single invalid byte determines the return value."),
    ),
    "ft_str_is_numeric": (
        ("Confira como o exercício trata texto vazio e dígitos ímpares.", "Check how the exercise treats empty strings and odd digits."),
        ("Primeiro verifique se o caractere é um dígito. A diferença em relação a '0' permite testar se é par.", "First check that the character is a digit. Its distance from '0' lets you test whether it is even."),
    ),
    "ft_str_is_lowercase": (
        ("Quais caracteres além das minúsculas o enunciado aceita?", "Which characters besides lowercase letters are accepted?"),
        ("Compare cada caractere com o intervalo de 'a' a 'z' e com o caractere espaço.", "Compare each character with the range 'a' through 'z' and with the space character."),
    ),
    "ft_str_is_uppercase": (
        ("Lembre de verificar separadamente a string vazia.", "Remember to check the empty string separately."),
        ("O caractere passa se estiver no intervalo de maiúsculas ou no de dígitos.", "A character passes if it is in the uppercase range or the digit range."),
    ),
    "ft_str_is_printable": (
        ("Quais são o primeiro e o último byte permitidos?", "What are the first and last permitted bytes?"),
        ("Teste os limites inclusive. Use espaço, '!' e '~' para conferir sua condição.", "Check the bounds inclusively. Try space, '!', and '~' to verify your condition."),
    ),
    "ft_strupcase": (
        ("Onde acaba o trecho em que você pode alterar letras?", "Where does the part you can modify end?"),
        ("Avance até o primeiro ponto ou o terminador. Nesse trecho, converta apenas de 'a' a 'z'.", "Advance up to the first dot or the terminator. Convert only 'a' through 'z' in that part."),
    ),
    "ft_strlowcase": (
        ("Experimente uma string sem hífen e outra que começa com hífen.", "Try one string without a hyphen and another that begins with it."),
        ("Separe a busca pelo primeiro hífen da conversão das maiúsculas que vêm depois.", "Separate the search for the first hyphen from converting the uppercase letters that follow."),
    ),
    "ft_strcapitalize": (
        ("Como identificar o começo de uma palavra no meio da string?", "How can you identify a word beginning in the middle of the string?"),
        ("Verifique se está na posição inicial ou logo após um hífen. Só ali uma letra pode ficar maiúscula.", "Check whether you are at the start or immediately after a hyphen. A letter can be uppercase only there."),
    ),
    "ft_strlcpy": (
        ("Distinga o comprimento da origem do número de bytes que cabem no destino.", "Distinguish the source length from the number of bytes that fit in the destination."),
        ("Quando há espaço, reserve um byte para o terminador.", "When there is room, reserve one byte for the terminator."),
    ),
    "ft_putstr_non_printable": (
        ("Separe os bytes que saem diretamente dos que ganham três caracteres na saída.", "Separate bytes printed directly from those that produce three output characters."),
        ("Para um byte sem sinal, divisão e resto por 16 indicam as duas posições em 0123456789ABCDEF.", "For an unsigned byte, division and remainder by 16 index the two digits in 0123456789ABCDEF."),
    ),
    "print_memory": (
        ("Desenhe uma linha completa de oito bytes e depois uma linha com apenas dois.", "Sketch a full eight-byte row and then one with only two bytes."),
        ("Para cada grupo, percorra os mesmos bytes duas vezes, primeiro para os pares hexadecimais e depois para o texto.", "Walk the bytes of each group twice, first for the hex pairs and then for the text."),
    ),
    "ft_strcmp": (
        ("Escolha o que fazer quando as letras diferem só em maiúscula e minúscula.", "Decide how to handle letters that differ only in case."),
        ("Compare um par por vez. A primeira diferença ou o fim de uma string decide o retorno.", "Compare one pair at a time. The first difference or the end of a string determines the result."),
    ),
    "ft_strncmp": (
        ("O que acontece se n for zero ou se a diferença só aparecer depois dos primeiros n bytes?", "What happens if n is zero or the first difference occurs after the first n bytes?"),
        ("Compare byte a byte enquanto houver posições disponíveis. Pare na primeira diferença ou no terminador.", "Compare one byte at a time while positions remain. Stop at the first difference or terminator."),
    ),
    "ft_strcat": (
        ("Teste no papel os casos em que um ou ambos os textos estão vazios.", "Work through cases where one or both strings are empty."),
        ("Encontre o terminador de destino. Decida ali se entra um hífen antes de copiar a origem.", "Find the end of the destination. Decide whether to insert a hyphen there before copying the source."),
    ),
    "ft_strncat": (
        ("O limite conta os caracteres lidos ou os dígitos acrescentados?", "Does the limit count characters read or digits appended?"),
        ("Use um índice para percorrer a origem e avance a posição de escrita apenas quando encontrar um dígito.", "Use one index to scan the source and advance the write position only upon finding a digit."),
    ),
    "ft_strstr": (
        ("O que deve acontecer quando o trecho procurado é vazio?", "What happens when the search string is empty?"),
        ("Compare o trecho a partir de cada posição candidata e guarde a posição inicial.", "Compare the substring starting at each candidate position and track the start."),
    ),
    "ft_strlcat": (
        ("Calcule quanto da capacidade já é ocupado pelo conteúdo de dest e pelo terminador.", "Calculate how much capacity the existing destination and its terminator already use."),
        ("Conte os caracteres novos enquanto houver espaço e coloque o terminador após o último deles.", "Count newly appended characters while there is room and place the terminator after them."),
    ),
    "fizzbuzz": (
        ("Liste os números de 1 a 15 e destaque o que 15 tem de especial.", "List the numbers from 1 to 15 and identify what makes 15 special."),
        ("Verifique a divisibilidade por 3 e 5 antes de escolher o texto de cada linha.", "Check divisibility by both 3 and 5 before choosing the text of each line."),
    ),
    "first_word": (
        ("Separe a busca do início da busca do fim da primeira palavra.", "Separate the search for the first word's start from the search for its end."),
        ("Depois de pular os separadores iniciais, pare no próximo separador ou no fim.", "After skipping leading separators, stop at the next separator or the end."),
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
