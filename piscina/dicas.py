"""Pistas de treino, da abordagem geral ao próximo passo."""

from itertools import accumulate, zip_longest

from .caracteristicas import caracteristicas_para

PISTAS = {
    "strlen_until_tab": (
        ("Use um índice para medir o prefixo. A condição de avanço precisa permitir espaços comuns.",
         "Measure the prefix with an index. The loop condition must allow ordinary spaces."),
        ("Pare se o byte atual for '\\0' ou '\\t'. Retorne o índice em que parou.",
         "Stop when the current byte is '\\0' or '\\t'. Return the index where you stopped."),
    ),
    "print_nonempty_params_back": (
        ("Comece pelo índice argc - 1 e pare após argv[1]. Um argumento que começa pelo terminador deve ser pulado.",
         "Start at argc - 1 and stop after argv[1]. Skip an argument that starts with its terminator."),
        ("Mantenha a ordem dos bytes de cada argumento. Escreva a quebra só depois de imprimir um argumento não vazio.",
         "Keep the bytes inside each argument in order. Write the newline only after printing a nonempty argument."),
    ),
    "hex_char_to_digit": (
        ("Divida os símbolos válidos em três faixas: dígitos, letras maiúsculas e letras minúsculas.",
         "Group the valid symbols into three ranges: digits, uppercase letters, and lowercase letters."),
        ("Use a distância ao primeiro símbolo da faixa. A e a têm valor 10.",
         "Use the distance from the first symbol in each range. Both A and a have value 10."),
    ),
    "digit_to_hex_char": (
        ("Verifique se o valor cabe nas faixas 0–9 ou 10–15 antes da conversão.",
         "Check whether the value lies in the range 0–9 or 10–15 before converting it."),
        ("Use '0' para começar a primeira faixa e 'A' para começar a segunda.",
         "Start the first range from '0' and the second from 'A'."),
    ),
    "md5_uppercase": (
        ("Calcule o digest em bytes e faça a escolha da caixa ao escrever a saída em hexadecimal.",
         "Compute the digest in bytes and choose letter case when writing the hexadecimal output."),
        ("Use uma tabela de 16 caracteres. O índice 10 começa as letras com A.",
         "Use a table of 16 characters. Index 10 starts the letters with A."),
    ),
    "check_mate_pawns_down": (
        ("Separe as ameaças de uma casa, como as de peão, das buscas em linha dos bispos, torres e rainhas.",
         "Separate one-square threats such as pawn attacks from the line searches for bishops, rooks, and queens."),
        ("Se o índice da linha aumenta para baixo, procure o peão uma linha acima do rei.",
         "If row indices increase downward, look for the pawn one row above the king."),
    ),
    "moment_minutes": (
        ("Compare duration com 60 para escolher a unidade. O singular depende da quantidade que será exibida.",
         "Compare duration with 60 to choose the unit. The displayed quantity determines whether to use the singular."),
        ("Divisão inteira por 60 descarta os segundos restantes. Reserve espaço para o número, a unidade, o sufixo e o terminador.",
         "Integer division by 60 drops the remaining seconds. Leave room for the number, unit, suffix, and terminator."),
    ),
    "ft_print_comb": (
        ("Use três variáveis char e três laços while. O primeiro dígito só precisa ir até '7', pois ainda faltam dois maiores.",
         "Use three char variables and three while loops. The first digit only needs to reach '7', because two larger digits must follow."),
        ("Para cada primeiro dígito, comece o segundo um acima dele. Faça o mesmo para o terceiro. Depois de 789, pule a vírgula e o espaço.",
         "For each first digit, start the second one higher. Do the same for the third digit. Skip the comma and space after 789."),
    ),
    "ft_print_comb2": (
        ("Use dois laços. Para cada a, comece b em a + 1. A última dupla é 98 99.",
         "Use two loops. For each a, start b at a + 1. The last pair is 98 99."),
        ("Divida por 10 para achar a dezena e use % 10 para a unidade. Some '0' a cada valor antes de escrever o caractere.",
         "Divide by 10 for the tens digit and use % 10 for the units digit. Add '0' to each value before writing the character."),
    ),
    "ft_putnbr": (
        ("Em 305, os divisores 100, 10 e 1 revelam os dígitos da esquerda para a direita. A cada passo, calcule (n / divisor) % 10.",
         "For 305, the divisors 100, 10 and 1 reveal the digits from left to right. At each step, compute (n / divisor) % 10."),
        ("Copie nb para um long long antes de trocar o sinal. Assim, até -2147483648 pode virar uma magnitude positiva. Para zero, comece com divisor 1.",
         "Copy nb into a long long before changing its sign. That lets even -2147483648 become a positive magnitude. For zero, start with divisor 1."),
    ),
    "ft_print_combn": (
        ("Guarde os n dígitos em um vetor. Para n = 3, comece com 012 e tente avançar a partir do último dígito.",
         "Store the n digits in an array. For n = 3, start at 012 and try to advance from the last digit."),
        ("Em 019, o 9 já chegou ao seu limite. Avance o 1 para 2 e coloque o menor dígito possível depois dele. O próximo grupo é 023.",
         "In 019, the 9 has reached its limit. Advance the 1 to 2 and put the smallest possible digit after it. The next group is 023."),
    ),
    "ft_print_memory": (
        ("Trate uma linha por vez. Use no máximo 16 bytes da entrada e separe o endereço, os bytes em hexadecimal e o texto em operações distintas.",
         "Print one line at a time. Use at most 16 input bytes and handle the address, hexadecimal bytes, and text in separate steps."),
        ("Use uintptr_t de <stdint.h> para converter o endereço em um inteiro. Para cada byte, x / 16 dá o primeiro dígito hexadecimal e x % 16 dá o segundo.",
         "Use uintptr_t from <stdint.h> to convert the address to an integer. For each byte, x / 16 gives the first hex digit and x % 16 the second."),
    ),
    "ft_sort_int_tab": (
        ("Compare dois vizinhos. Se o da esquerda for maior, troque os dois, como no ft_swap.",
         "Compare two neighbors. If the left one is greater, swap them as in ft_swap."),
        ("Uma passagem completa leva o maior valor para a última posição. Encurte a próxima passagem em uma posição.",
         "A full pass moves the largest value to the last position. Shorten the next pass by one position."),
    ),
    "ft_atoi": (
        ("Use um laço para pular os espaços em branco e outro para ler os sinais. Troque o sinal a cada '-'.",
         "Use one loop to skip whitespace and another to read signs. Flip the sign for each '-'."),
        ("Ao ler '4' e depois '2', converta cada caractere subtraindo '0'. Multiplique o total por 10 antes de somar o próximo dígito.",
         "When reading '4' then '2', convert each character by subtracting '0'. Multiply the total by 10 before adding the next digit."),
    ),
    "ft_putnbr_base": (
        ("Antes de escrever, conte os símbolos e confira se a base contém sinais ou símbolos repetidos.",
         "Before writing, count the symbols and check for signs or repeated symbols in the base."),
        ("Reaproveite o ft_putnbr. Troque o 10 pelo tamanho da base e use base[dígito] para escolher o caractere.",
         "Reuse the approach from ft_putnbr. Replace 10 with the base size and use base[digit] to choose the character."),
    ),
    "ft_atoi_base": (
        ("Valide o alfabeto e reaproveite a leitura de espaços e sinais do ft_atoi.",
         "Validate the alphabet and reuse the whitespace and sign handling from ft_atoi."),
        ("Em base \"0123456789ABCDEF\", A vale 10 porque está no índice 10. Multiplique o total pelo tamanho da base antes de somar esse índice.",
         "In base \"0123456789ABCDEF\", A has value 10 because it is at index 10. Multiply the total by the base size before adding that index."),
    ),
    "ft_atoi_base_exam": (
        ("Transforme cada caractere em um valor de 0 a 15. Subtrair 'a' ou 'A' e somar 10 dá o mesmo valor para as duas caixas.",
         "Turn each character into a value from 0 to 15. Subtracting 'a' or 'A' and adding 10 gives the same value for both cases."),
        ("Aceite o dígito apenas se seu valor for menor que str_base. Em cada passo válido, multiplique o acumulador por str_base e some o dígito.",
         "Accept a digit only if its value is below str_base. At each valid step, multiply the accumulator by str_base and add the digit."),
    ),
    "ft_recursive_factorial": (
        ("Comece pelos mesmos casos do fatorial com while. Entrada negativa dá 0, e 0! e 1! dão 1.",
         "Start with the same cases as the factorial with while. Negative input gives 0, and 0! and 1! give 1."),
        ("Em vez de continuar multiplicando no laço, escreva 4! como 4 × 3!. A chamada recebe um número menor e para ao chegar a 1.",
         "Instead of continuing to multiply in a loop, write 4! as 4 × 3!. Each call takes a smaller number and stops at 1."),
    ),
    "ft_strdup": (
        ("Conte os caracteres como em ft_strlen. Aloque também um byte para '\\0'.",
         "Count the characters as in ft_strlen. Allocate one extra byte for '\\0'."),
        ("Confira o retorno de malloc antes de escrever. Copie da esquerda para a direita como em ft_strcpy.",
         "Check the result of malloc before writing. Copy from left to right as in ft_strcpy."),
    ),
    "ft_split": (
        ("Percorra a cadeia pulando os separadores. Quando encontrar um caractere que não é separador, conte uma palavra e avance até o fim dela.",
         "Walk the string and skip separators. When you find a character that is not a separator, count one word and advance to its end."),
        ("Aloque um ponteiro para cada palavra mais uma posição para NULL. Em uma segunda passagem, copie cada palavra como no ft_strdup.",
         "Allocate one pointer for each word plus a slot for NULL. On a second pass, copy each word as in ft_strdup."),
    ),
    "add_decimal_strings": (
        ("Separe sinal e magnitude e descarte os zeros à esquerda antes de comparar os números.",
         "Separate sign from magnitude and skip leading zeroes before comparing numbers."),
        ("Some magnitudes de mesmo sinal. Para sinais diferentes, subtraia a menor da maior e use o sinal da maior quando o resultado for diferente de zero.",
         "Add magnitudes with equal signs. For opposite signs, subtract the smaller from the larger and use the larger magnitude's sign for a nonzero result."),
    ),
    "label_islands": (
        ("Percorra o mapa por linhas. Ao achar um #, comece a marcar sua ilha com o próximo dígito.",
         "Scan the map row by row. When you find a #, start marking its island with the next digit."),
        ("Marque a célula antes de visitar seus quatro vizinhos. Verifique os limites antes de ler cada vizinho.",
         "Mark the cell before visiting its four neighbors. Check bounds before reading each neighbor."),
    ),
    "longest_graph_cycle": (
        ("Represente as arestas com uma matriz ou uma máscara de vizinhos para cada vértice.",
         "Represent edges with an adjacency matrix or one neighbor mask per vertex."),
        ("Explore caminhos a partir de cada vértice e marque os visitados no caminho atual. Conte um ciclo quando puder voltar ao início após visitar pelo menos três vértices distintos.",
         "Explore paths from each vertex and track vertices on the current path. Count a cycle when you can return to the start after visiting at least three distinct vertices."),
    ),
    "match_brackets": (
        ("Guarde os delimitadores pendentes em uma pilha na ordem em que aparecem.",
         "Store pending delimiters on a stack in the order they appear."),
        ("Ao fechar, confira o topo da pilha antes de removê-lo. No fim, a pilha precisa estar vazia.",
         "On a closing delimiter, check the top before popping it. The stack must be empty at the end."),
    ),
    "md5_text": (
        ("Calcule o tamanho com preenchimento, considerando o byte 0x80 e os oito bytes reservados para o tamanho original em bits.",
         "Compute the padded length, including the 0x80 byte and eight bytes for the original bit length."),
        ("Leia cada bloco como 16 palavras de 32 bits em little-endian. Use valores sem sinal para as somas e rotações.",
         "Read each block as 16 little-endian 32-bit words. Use unsigned values for additions and rotations."),
    ),
    "parse_ascii_decimal": (
        ("Ignore os espaços em branco antes de procurar o sinal. Consuma no máximo um sinal.",
         "Skip whitespace before checking the sign. Consume at most one sign."),
        ("Para cada dígito, multiplique o acumulador por dez e some o valor do dígito. Considere o caso de INT_MIN ao aplicar o sinal.",
         "For each digit, multiply the accumulator by ten and add the digit value. Account for INT_MIN when applying the sign."),
    ),
    "reverse_word_order": (
        ("Comece no terminador da cadeia e procure o fim da primeira palavra a imprimir, andando para trás.",
         "Start at the null terminator and walk backward to find the end of the first word to print."),
        ("Use um intervalo de ponteiros para localizar cada palavra. Escreva o intervalo na ordem original e depois procure a palavra anterior.",
         "Use a pointer range to find each word. Print that range in its original order, then look for the previous word."),
    ),
    "run_brainfuck": (
        ("Separe a posição no código da posição na fita. Uma controla o comando atual e a outra seleciona a célula.",
         "Keep separate positions for code and tape. One selects the current command and the other selects the active cell."),
        ("Antes de executar, empilhe as posições de [ e associe cada uma ao ] correspondente.",
         "Before execution, push the positions of [ onto a stack and pair each with its matching ]."),
    ),
    "sort_linked_list": (
        ("Mantenha uma lista ordenada e insira nela cada nó retirado do início da lista original.",
         "Keep a sorted list and insert each node taken from the head of the original list."),
        ("Avance até o primeiro nó que deve vir depois do nó atual. Passe pelos equivalentes para preservar sua ordem.",
         "Advance to the first node that belongs after the current node. Pass equivalent nodes to preserve their order."),
    ),
    "sort_words_by_length": (
        ("Represente cada palavra com seu endereço inicial e seu comprimento.",
         "Represent each word with its starting address and length."),
        ("Compare primeiro os comprimentos. Para um empate, percorra as duas palavras até encontrar bytes diferentes.",
         "Compare lengths first. On a tie, scan both words until finding different bytes."),
    ),
    "split_ascii_whitespace": (
        ("Conte as palavras após pular grupos de separadores. Reserve também uma posição para o ponteiro NULL.",
         "Count words after skipping delimiter runs. Reserve one extra slot for the NULL pointer."),
        ("Para cada palavra, reserve seu comprimento mais um byte. Se malloc falhar, libere as palavras anteriores e o vetor.",
         "For each word, allocate its length plus one byte. If malloc fails, free earlier words and the array."),
    ),
    "evaluate_rpn": (
        ("Acumule os números em uma pilha. Um operador precisa encontrar pelo menos dois valores disponíveis.",
         "Push each number onto a stack. An operator needs at least two available values."),
        ("O valor que sair primeiro é o operando da direita. Faça a operação em um tipo mais largo antes de conferir o intervalo.",
         "The first value popped is the right operand. Compute in a wider type before checking the result range."),
    ),
    "format_integer_base": (
        ("Converta o módulo do número. Divisões pela base dão o tamanho, e os restos dão os dígitos de trás para frente.",
         "Convert the magnitude. Dividing by the base gives the length, and the remainders give digits from right to left."),
        ("Separe espaço para o terminador e para o sinal. Trate INT_MIN sem tentar negá-lo em um int.",
         "Reserve space for the terminator and sign. Handle INT_MIN without negating it as an int."),
    ),
    "prime_factorization": (
        ("Comece pelo divisor 2 e mantenha o mesmo divisor depois de cada divisão exata.",
         "Start with divisor 2 and reuse the same divisor after each exact division."),
        ("Ao passar da raiz do valor restante, o resto maior que 1 já é primo.",
         "Once the divisor exceeds the square root of the remaining value, any remainder above 1 is prime."),
    ),
    "remove_matching_nodes": (
        ("Percorra os endereços dos ponteiros que levam a cada nó, começando pelo endereço da cabeça.",
         "Walk the addresses of the links leading to each node, starting with the address of the head."),
        ("Em uma remoção, copie o ponteiro proximo antes de liberar o nó. Reavalie o mesmo vínculo para remover ocorrências consecutivas.",
         "When removing a node, copy its next pointer before freeing it. Recheck the same link for consecutive matches."),
    ),
    "show_memory_rows": (
        ("Trabalhe em blocos de até 16 bytes. Para cada byte, use divisão e resto por 16 para obter dois dígitos.",
         "Process blocks of up to 16 bytes. Divide each byte by 16 and use the remainder for the two digits."),
        ("Monte a coluna hexadecimal até completar sua largura. Em seguida, acrescente os dois espaços e a coluna ASCII usando os mesmos bytes.",
         "Build and pad the hex column first. Then append the two spaces and the ASCII column using the same bytes."),
    ),
    "show_char": (
        ("Inclua <unistd.h> para declarar write.", "Include <unistd.h> to declare write."),
        ("Use 1 para a saída padrão, &c para o endereço e 1 para escrever um byte.", "Use 1 for standard output, &c for the address, and 1 to write one byte."),
    ),
    "print_pair": (
        ("Cada parâmetro char contém um dos caracteres pedidos.", "Each char parameter holds one requested character."),
        ("Faça uma chamada de write para cada caractere, na ordem dos parâmetros.", "Make one write call for each character, in parameter order."),
    ),
    "set_to_ten": (
        ("value guarda o endereço do inteiro.", "value stores the address of the integer."),
        ("Use *value para acessar o inteiro e atribuir um novo valor.", "Use *value to access the integer and assign a new value."),
    ),
    "has_argument": (
        ("O nome do programa ocupa argv[0] e já conta em argc.", "The program name is argv[0] and already counts toward argc."),
        ("Compare argc com 1 antes de escolher a mensagem.", "Compare argc with 1 before selecting the message."),
    ),
    "first_argument_letter": (
        ("Confira argc antes de acessar argv[1].", "Check argc before accessing argv[1]."),
        ("O primeiro byte do texto é argv[1][0]. Se ele for zero, escreva só a quebra.", "The first byte is argv[1][0]. If it equals zero, write only the newline."),
    ),
    "duplicate_text": (
        ("Conte os caracteres da cadeia antes de chamar malloc.", "Count the string's characters before calling malloc."),
        ("Reserve um byte a mais para '\\0' e confira o retorno de malloc antes de copiar.", "Reserve one more byte for '\\0' and check malloc's return value before copying."),
    ),
    "list_node_count": (
        ("Comece no endereço recebido e mantenha um contador inicializado em zero.", "Start at the given address and initialize a counter to zero."),
        ("Enquanto houver um nó, some um e avance para o campo proximo.", "While a node exists, count it and move to its proximo field."),
    ),
    "beacon_line": (
        ("Use write com descritor 1 para mandar o aviso à saída padrão do terminal.", "Use write with descriptor 1 to send the message to the terminal's standard output."),
        ("Inclua a quebra final na quantidade que você passa a write.", "Include the final newline in the byte count passed to write."),
    ),
    "draw_meter": (
        ("Use um contador inteiro para escrever n barras com write(1, ..., 1).", "Use an integer counter to write n bars with write(1, ..., 1)."),
        ("Escreva os colchetes fora do laço que imprime as marcas.", "Write the brackets outside the loop that prints the marks."),
    ),
    "draw_bridge": (
        ("Teste n antes de emitir as pontas. Use um while apenas para os caracteres do meio.", "Check n before emitting the endpoints. Use a while loop for the middle characters only."),
        ("Para larguras a partir de dois, reserve as duas pontas e preencha o restante com =.", "For widths of two or more, reserve the endpoints and fill the inside with =."),
    ),
    "mark_spacing": (
        ("Use um while para emitir um x por iteração e inspecione o contador antes de emitir /.", "Use a while loop to emit one x per iteration and check the counter before emitting /."),
        ("Depois de cada marca, escreva a barra apenas se ainda restar outra marca.", "After each mark, write a slash only if another mark remains."),
    ),
    "lamp_cycle": (
        ("Declare um contador inteiro e repita as emissões de r, v e a com um ciclo de três posições.", "Use an integer counter and emit r, v, and a on a three-position cycle."),
        ("O resto da divisão do índice por 3 pode escolher a letra.", "The index modulo 3 can select the letter."),
    ),
    "print_tally": (
        ("Use um while que começa na primeira posição e escolha o caractere antes de chamar write.", "Start a while loop at position one and choose the character before calling write."),
        ("Se a contagem começa em um, a barra aparece quando o resto por cinco é zero.", "When counting from one, a slash belongs where the remainder modulo five is zero."),
    ),
    "draw_stairs": (
        ("Declare dois contadores inteiros, um para a linha atual e outro para os asteriscos daquela linha.", "Declare two integer counters, one for the current row and one for its asterisks."),
        ("Use um laço para as linhas e outro para produzir os asteriscos de cada linha.", "Use one loop for the rows and one for their asterisks."),
    ),
    "three_line_bars": (
        ("Use write com descritor 1 para escrever no terminal. Em C, \\n separa as linhas dentro de uma cadeia.", "Use write with descriptor 1 to print to the terminal. In C, \\n separates lines in a string."),
        ("Conte os caracteres da saída inteira antes de chamar write.", "Count the characters in the entire output before calling write."),
    ),
    "count_words": (
        ("Percorra a cadeia com while e conte a passagem de um separador para uma letra ou outro byte da palavra.", "Walk the string with while and count transitions from a separator to a word character."),
        ("Guarde se a posição anterior fazia parte de uma palavra.", "Track whether the previous position belonged to a word."),
    ),
    "spot_marker": (
        ("Antes de ler o texto, confira quantos argumentos chegaram.", "Before reading the string, check how many arguments arrived."),
        ("A busca pode parar quando achar @, chegar a : ou atingir o fim da string.", "The search can stop at @, at :, or at the end of the string."),
    ),
    "print_locker_labels": (
        ("Use um laço com índice de 1 a n. A cada volta, escreva L e o dígito correspondente.", "Loop with an index from 1 to n. On each iteration, write L and the corresponding digit."),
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

for nome, inicio, passo in (
    ("show_alphabet", "'A'", "++"), ("print_letters_up", "'A'", "++"),
    ("show_reverse_alphabet", "'Z'", "--"), ("print_letters_down", "first", "--"),
    ("show_digits_down", "'9'", "--"),
):
    PISTAS[nome] = (
        (f"Declare um char com valor inicial {inicio}.", f"Declare a char starting at {inicio}."),
        (f"Escreva a posição atual, depois use {passo}. Inclua o limite na condição do while.",
         f"Write the current character, then use {passo}. Include the endpoint in the while condition."),
    )


# Exercícios que praticam a mesma operação podem compartilhar a primeira pista.
ABORDAGENS = (
    ("largest_block", "Use dois contadores inteiros para o tamanho da sequência atual e para o maior tamanho encontrado.", "Use two integer counters for the current run length and the longest run so far."),
    ("split_commas", "Percorra argv[1] com while. Antes de chamar write, escolha entre o byte original e uma quebra de linha.", "Walk argv[1] with while. Before calling write, choose the original byte or a newline."),
    ("sign_ranges count_matching_signs", "Classifique o sinal de cada argumento olhando o primeiro caractere e os dígitos seguintes. Um texto de zeros representa zero mesmo com sinal.", "Classify each argument using its first character and following digits. All-zero digits represent zero regardless of the sign."),
    ("interleave_strings", "Declare um índice inteiro para cada texto. Avance apenas o índice do texto cujo byte acabou de ser escrito.", "Declare an integer index for each string. Advance only the index of the string whose byte you just wrote."),
    ("repeat_marks", "Converta o char do dígito em int com c - '0'. Use essa contagem em um while para escrever os asteriscos da linha.", "Convert the digit char with c - '0'. Use that count in a while loop to print the line's asterisks."),
    ("count_case_switches", "Compare cada letra com a anterior e use as faixas de 'A' a 'Z' e de 'a' a 'z' para distinguir maiúsculas de minúsculas.", "Compare each letter with its neighbor and use the ranges 'A' through 'Z' and 'a' through 'z' to distinguish case."),
    ("balance_parentheses", "Use um int para contar quantas aberturas ainda esperam fechamento. Verifique se esse contador chegou a ficar negativo.", "Use an int to count openings still waiting for a closing character. Check whether the count ever becomes negative."),
    ("reduce_fraction", "Encontre um divisor comum antes de modificar os dois inteiros apontados. Depois divida ambos pelo mesmo valor.", "Find a common divisor before modifying the two pointed-to values. Then divide both by that number."),
    ("second_distinct", "Guarde em dois ints os maiores valores distintos vistos até agora. Use uma condição separada para detectar repetição do maior.", "Keep the two greatest distinct values seen so far in two ints. Use a separate condition to detect duplicates of the maximum."),
    ("max_window_sum", "Calcule a soma dos primeiros k inteiros e atualize-a ao deslocar a janela, retirando o que saiu e somando o que entrou.", "Sum the first k integers and then update the sum as the window moves by removing the outgoing value and adding the incoming value."),
    ("shift_array_left", "Verifique n antes de calcular k % n. O resto é o deslocamento que realmente precisa ser feito.", "Check n before calculating k % n. The remainder is the shift you actually need."),
    ("sum_up_to_limit", "Comece em passo e some o mesmo passo ao contador após cada iteração do while.", "Start at passo and add the same step to the counter after each while iteration."),
    ("even_report sign_panel inventory_labels", "Declare a função auxiliar no arquivo .h, inclua-o no main.c e chame a função ao percorrer os argumentos.", "Declare the helper in the .h file, include it in main.c, and call it while walking the arguments."),
    ("count_stdin_lines normalize_stdin_tabs stream_tag_lines mask_stream_values stream_first_chunk stream_record_edges", "Guarde em ssize_t quantos bytes read(0, ...) devolveu. Use um índice para tratar somente os bytes lidos, testando o caractere especial do enunciado.", "Store the count returned by read(0, ...) in ssize_t. Index only the bytes read and check for the special character from the prompt."),
    ("cut_single_hash", "Ao encontrar #, leia o byte seguinte. Se for outro #, avance duas posições antes de continuar.", "When you find #, inspect the next byte. If it is another #, advance two positions before continuing."),
    ("longest_label", "Declare uma variável para guardar o argumento vencedor e um contador para seu comprimento. Atualize os dois também no empate.", "Store the winning argument and its length. Update both on a tie as well."),
    ("route_arg_flags", "Conte as barras em cada argv[i]. Guarde a posição da barra e compare com o início e o fim do texto.", "Count the slashes in each argv[i]. Store the slash position and check it against the start and end of the string."),
    ("read_lamp_code", "Use um int inicializado em zero. A cada byte válido, multiplique o acumulado por 2 antes de somar o bit daquele byte.", "Start an int at zero. For each valid byte, double the accumulator before adding the bit represented by that byte."),
    ("packing_boxes", "Divida peças pela capacidade e verifique com % se alguma peça exige uma caixa extra.", "Divide the pieces by the capacity and use % to check whether the leftovers require one more box."),
    ("first_steep_drop", "Comece no índice 1 e compare cada leitura com a anterior. Use long long antes da subtração para aceitar qualquer int.", "Start at index 1 and compare each value with the previous one. Convert to long long before subtracting to support any int."),
    ("rising_run_length", "Use dois contadores inteiros. Um guarda a sequência atual e volta a 1 quando a próxima leitura deixa de aumentar.", "Use two integer counters. One tracks the current run and returns to 1 when the next reading stops increasing."),
    ("compare_digit_counts", "Crie uma função auxiliar que usa while e compara cada char com '0' e '9'. Compare as duas contagens retornadas.", "Write a helper with while that checks each char against '0' and '9'. Compare the two counts it returns."),
    ("copy_after_slash join_route_parts", "Ache os limites dos trechos usando índices antes de copiar os bytes para destino. Termine a saída com '\\0'.", "Find the segment boundaries with indices before copying bytes into the destination. Terminate the output with '\\0'."),
    ("shared_tail_length", "Encontre o comprimento de cada texto para iniciar a comparação nos dois últimos bytes.", "Find the length of each string so you can compare starting at the two final bytes."),
    ("budget_parcels", "Guarde o custo do próximo lote em um int e use while enquanto o saldo for suficiente para esse custo.", "Store the next batch cost in an int and loop while the balance covers that cost."),
    ("drop_sum_by_three", "Use n <= 0 como caso de parada. Para continuar, passe n - 3 na chamada recursiva.", "Use n <= 0 as the base case. Continue by passing n - 3 to the recursive call."),
    ("align_shifted_pulses", "Percorra os instantes do primeiro pulso somando a ao contador. Teste (t + deslocamento) % b em cada um.", "Walk the first pulse's times by adding a to the counter. Check (t + deslocamento) % b at each time."),
    ("copy_even_tokens", "Percorra os campos separados por : e conte o comprimento de cada trecho antes de reservar espaço com malloc.", "Walk the colon-separated fields and count each segment's length before allocating memory."),
    ("sensor_band.h", "Defina os limites como macros e faça a macro de teste comparar o argumento com os dois limites usando &&.", "Define the limits as macros, then compare the test macro's argument against both with &&."),
    ("grid_dimensions.h", "Defina o tamanho da grade com #define. Multiplique a linha pelo número de colunas antes de adicionar a coluna.", "Use #define for the grid dimensions. Multiply the row by the number of columns before adding the column index."),
    ("event_window.h", "Declare os tipos com os nomes pedidos e proteja a inclusão com #ifndef antes de adicionar as operações do cabeçalho.", "Declare the types with the requested names and guard the header with #ifndef before adding its operations."),
    ("beacon_line wave_line", "Passe 1 como primeiro argumento de write para escrever a linha no terminal, incluindo o byte '\\n'.", "Pass 1 as the first argument to write to print the line to the terminal, including its '\\n' byte."),
    ("print_double_band print_gate print_signal_panel", "Use um contador inteiro por sequência repetida e chame write para emitir um byte por iteração.", "Use an integer counter for each repeated sequence and call write to emit one byte per iteration."),
    ("seat_map_row draw_waypoints countdown_marks draw_hollow_corner", "Use um laço que percorra as posições e decida qual símbolo escrever a partir do índice atual.", "Loop through the positions and use the current index to choose which character to write."),
    ("show_even_digits", "Use um char que começa em '0' e avança de dois em dois em um while.", "Use a char starting at '0' and increment it by two in a while loop."),
    ("show_zero_sign show_temperature_tag", "Declare um char para guardar o símbolo a imprimir e use if para escolher seu valor antes de chamar write.", "Declare a char to hold the output symbol and set it with if before calling write."),
    ("show_increasing_triplets show_decreasing_triplets show_ticket_pairs show_gap_pairs", "Use um laço por posição do grupo. Os limites do próximo laço dependem da posição já escolhida.", "Use one loop per position in the group. The next loop's bounds depend on the position already chosen."),
    ("show_digit_groups show_letter_groups", "Guarde o grupo atual em um vetor. Avance a última posição que ainda pode mudar e complete as posições seguintes em ordem crescente.", "Store the current group in an array. Advance the last position that can still change and fill the following positions in increasing order."),
    ("count_queen_layouts count_corner_queen_layouts", "Crie uma função recursiva que resolva uma posição de cada vez. Use o índice da posição para detectar quando o arranjo está completo.", "Write a recursive function that handles one position at a time. Use the position index to detect a complete arrangement."),
    ("show_decimal_value show_bracketed_integer write_count write_octal write_fixed_counter show_text_entries show_bracketed_entries", "Use divisão inteira e resto para obter os dígitos. Some '0' para converter um dígito em char.", "Separate the digits with integer division and remainder. Convert each digit from 0 to 9 to char by adding '0'."),
    ("digit_to_char", "Some o inteiro recebido ao caractere '0'. Os caracteres de '0' a '9' ficam em posições consecutivas.", "Add the received integer to '0'. The characters from '0' through '9' are consecutive."),
    ("char_to_digit", "Subtraia '0' do char recebido para obter um inteiro de 0 a 9.", "Subtract '0' from the input char to obtain an integer from 0 to 9."),
    ("set_to_zero increment_at_address set_through_two set_through_three", "Use * para seguir um endereço. Repita a operação para cada nível do ponteiro até chegar ao int que deve mudar.", "Use * to follow an address. Repeat once per pointer level until you reach the int you need to modify."),
    ("exchange_ints exchange_chars rotate_three order_two_bounds", "Guarde o valor apontado pelo primeiro ponteiro em uma variável temporária do mesmo tipo antes de sobrescrevê-lo.", "Store the value at the first pointer in a temporary of the same type before overwriting it."),
    ("split_minutes split_seconds divide_in_place store_remainder_first assign_to_boxes", "Calcule o quociente com / e o resto com %. Se um ponteiro também guarda uma entrada, preserve essa entrada até obter os dois resultados.", "Use / for the quotient and % for the remainder. If a pointer also holds an input, preserve that input until both results are available."),
    ("clamp_value record_bounds transfer_units keep_nearer_zero", "Use if para comparar os limites e os valores antes de atualizar os endereços de saída com *.", "Use if to compare the limits and values before writing to the output addresses with *."),
    ("show_text_line show_text_in_brackets write_text write_until_newline", "Use um ponteiro const char * para percorrer o texto. Chame write com descritor 1 e tamanho 1 para cada caractere escolhido.", "Walk the text with a const char * pointer. Call write with descriptor 1 and size 1 for each selected character."),
    ("text_length first_word_length count_text_bytes count_visible_nonspace", "Inicialize um contador inteiro e use um while que testa o caractere atual antes de contar.", "Initialize an integer counter and use a while loop that checks the current character before counting it."),
    ("reverse_ints reverse_until_zero swap_extremes", "Use um índice para cada ponta do trecho. Troque os elementos e avance os índices um em direção ao outro.", "Use an index for each end of the range. Swap the elements and move the indices toward each other."),
    ("sort_ints_down sort_readings_up insert_sorted_reading", "Guarde o elemento atual em uma variável e desloque os elementos anteriores até abrir espaço na posição correta.", "Save the current element and shift previous elements until there is room in the correct position."),
    ("copy_c_string copy_first_word copy_fixed_width copy_space_padded copy_line_safely copy_and_count_written", "Use um índice inteiro para ler src e gravar dst. O limite do laço depende do terminador e, quando existe, da capacidade.", "Use an integer index to read src and write dst. The loop's boundary depends on the terminator and, when present, the capacity."),
    ("is_letters_only is_digits_only is_lowercase_text is_uppercase_text is_visible_text is_letter_or_dash is_binary_text is_lower_or_underscore is_upper_or_digit is_printable_line", "Use um while até '\\0'. Compare o char atual com os limites pedidos e retorne 0 assim que algum caractere for inválido.", "Use a while loop until '\\0'. Compare the current char against the requested bounds and return 0 on the first invalid character."),
    ("make_text_uppercase make_text_lowercase uppercase_ascii_prefix lowercase_ascii_prefix capitalize_space_words capitalize_dash_words capitalize_route", "Em um while, teste a faixa da letra antes de convertê-la. Subtraia a letra base da faixa original e some a letra base da faixa desejada.", "In a while loop, check the character range before converting it. Subtract the range's starting letter, then add the start of the target range."),
    ("strip_hyphens compress_neighbors trim_tag_edges group_digits_first compact_zero_tail", "Use um índice de leitura e outro de escrita para identificar onde cada byte ou inteiro que fica deve ser colocado.", "Use separate read and write indices to locate where each retained byte or integer belongs."),
    ("mask_digits mask_bracket_digits last_digit", "Percorra a cadeia e use as comparações com '0' e '9' para reconhecer os dígitos sem chamar funções externas.", "Walk the string and check against '0' and '9' to recognize digits without external functions."),
    ("show_escaped_bytes show_hex_rows show_control_codes show_hex_triplets", "Use unsigned char para representar o byte. Divida por 16 para obter o primeiro dígito e use o resto para o segundo.", "Use unsigned char for each byte. Divide by 16 for the first hex digit and take the remainder for the second."),
    ("compare_texts compare_text_prefix compare_folded_text same_initial_bytes common_prefix", "Avance um índice enquanto os caracteres coincidirem e nenhum texto tiver acabado. Use a primeira posição que parou o laço para decidir o retorno.", "Advance an index while the characters agree and neither string has ended. Use the position that stopped the loop to decide what to return."),
    ("append_text append_text_prefix append_with_space append_before_dash append_to_capacity append_record_with_limit join_within_capacity", "Percorra dst até o terminador e use essa posição para começar a cópia. Se houver capacidade, reserve um byte para o '\\0'.", "Find the terminator in dst and start copying there. If there is a capacity, reserve a byte for '\\0'."),
    ("find_text_piece find_last_text_piece find_path_segment index_after", "Use um laço para visitar posições possíveis e compare o trecho a partir de cada posição, sem ler depois do terminador.", "Loop over possible positions and check the match starting there without reading beyond the terminator."),
    ("sum_digits", "Use um unsigned int para somar os dígitos. Separe o último com n % 10 e descarte-o com n / 10.", "Use an unsigned int for the digit sum. Extract the last digit with n % 10 and remove it with n / 10."),
    ("read_signed_decimal read_decimal_after_tabs", "Use um acumulador long long para aceitar a magnitude de INT_MIN. Para cada dígito, multiplique o acumulado por 10 e some c - '0'.", "Use a long long accumulator to hold the magnitude of INT_MIN. For each digit, multiply the accumulator by 10 and add c - '0'."),
    ("read_octal_digits read_badge_suffix ticket_minutes digit_balance_right", "Use um acumulador inteiro. O valor de um char decimal se obtém com c - '0'.", "Use an integer accumulator. For a decimal digit char, its value is c - '0'."),
    ("write_with_alphabet read_with_alphabet convert_digit_alphabets decimal_to_binary_text", "Calcule a base contando os caracteres do alfabeto. A posição do caractere de um dígito indica seu valor numérico.", "Count the alphabet characters to find the base. A digit character's position in the alphabet is its numerical value."),
    ("factorial_loop power_loop double_factorial_loop two_power_loop", "Inicialize o resultado em 1. Use um while com contador para multiplicar por um fator a cada iteração.", "Initialize the result to 1. Use a while loop and a counter to multiply by one factor per iteration."),
    ("factorial_recursive power_recursive double_factorial_recursive two_power_recursive fibonacci_term lucas_term stair_paths count_courier_routes", "Escreva as condições de parada antes da chamada recursiva. A chamada seguinte deve receber um índice ou expoente menor.", "Write the base cases before the recursive call. Pass a smaller index or exponent to the next call."),
    ("exact_square_root integer_square_floor is_prime_number is_composite_number prime_at_or_above previous_prime square_side_after", "Use um contador inteiro para os candidatos. O limite candidato <= n / candidato evita multiplicar dois ints grandes.", "Use an integer counter for candidates. The bound candidate <= n / candidate avoids multiplying large ints."),
    ("show_program_filename show_program_invocation", "argv[0] contém o nome usado para iniciar o programa. Use um ponteiro const char * e atualize-o depois de cada barra que encontrar.", "argv[0] holds the invocation name. Use a const char * pointer and update it after each slash you encounter."),
    ("show_arguments show_arguments_back show_odd_arguments show_arguments_back_marked arg_initials arg_separators read_even_positions short_label between_uppercase two_borders reverse_arg_endings wrap_nonempty_args", "Use argc para limitar o acesso a argv. Cada argv[i] é uma cadeia terminada em '\\0', e os dados depois do nome começam em argv[1].", "Use argc to bound access to argv. Each argv[i] is a string ending with '\\0', and user arguments begin at argv[1]."),
    ("show_sorted_arguments show_arguments_descending", "Ordene os ponteiros em argv a partir do índice 1. Compare cada par de argumentos com um while por caracteres.", "Sort the pointers in argv starting at index 1. Compare two arguments with a character-by-character while loop."),
    ("duplicate_lowercase_text reverse_copy copy_without_digits clone_text_core join_words_with_char join_nonempty_words split_by_separators split_words_and_spaces", "Conte primeiro quantos caracteres ou trechos vão para o resultado. Reserve espaço com malloc antes de copiar e inclua o terminador.", "Count the characters or segments in the result first. Allocate space before copying, including the terminator."),
    ("allocate_int_interval allocate_reverse_interval allocate_range_out allocate_steps_out even_range make_calibration_steps allocate_zip_sums merge_reading_runs", "Calcule a quantidade de inteiros antes de chamar malloc. Multiplique a quantidade por sizeof *vetor e use um índice para preencher.", "Compute the number of integers before calling malloc. Multiply it by sizeof *array and fill the array by index."),
    ("text_tools.h char_tools.h", "Declare os protótipos com ponto e vírgula usando #ifndef, #define e #endif para proteger o cabeçalho.", "Put the function declarations ending in semicolons inside an #ifndef, #define and #endif guard."),
    ("number_kind.h multiple_status.h", "Use um typedef enum para dar nome aos valores. A macro pode testar o resto da divisão de n.", "Use a typedef enum for the named values. The macro can check the remainder of n."),
    ("int_magnitude.h int_square.h", "Proteja o argumento da macro com parênteses em cada uso. Coloque parênteses em torno de toda a expressão da macro.", "Parenthesize the macro argument where it is used, and wrap the entire macro expression in parentheses."),
    ("grid_point.h grid_cell.h", "Declare os tipos dos campos na ordem pedida dentro do cabeçalho e use um include guard para permitir inclusões repetidas.", "Declare field types in the requested order in the header and use an include guard for repeated inclusion."),
    ("build_text_entries build_word_entries", "Reserve n + 1 elementos de struct s_text_entry com malloc. Use um índice para preencher os n registros antes do sentinela.", "Allocate n + 1 struct s_text_entry elements with malloc. Use an index to populate n records before the sentinel."),
    ("list_first_value list_add_values list_count_even list_last_occurrence list_sum_until list_first_descent remove_negative_prefix list_swap_neighbor_values", "Teste se o ponteiro do nó é NULL antes de acessar valor. Para avançar na lista, use o campo proximo.", "Check that the node pointer is not NULL before reading valor. Follow the proximo field to advance."),
    ("common_bits swap_equal_nibbles flag_transition_count swap_outer_pairs toggle_control_flags channel_checksum_slot lowest_active_channel", "Use uma máscara unsigned e operações como & e >> para ler uma posição sem alterar os outros bits.", "Use an unsigned mask and operations such as & and >> to read one position without changing the other bits."),
    ("count_leaves sum_tree count_left_only_nodes", "Faça NULL ser um caso de parada e aplique a função recursivamente aos ponteiros dos filhos.", "Make NULL a base case and call the function recursively on the child pointers."),
    ("point_quadrant move_point move_box_inside expire_ticket", "Acesse um campo da estrutura com -> a partir do ponteiro recebido. Trabalhe diretamente sobre o campo que o enunciado pede.", "Use -> to access a field through the struct pointer. Work directly on the field named in the prompt."),
    ("count_with_filter combine_values find_first_state apply_until_limit choose_last_top_score join_pairs_in_place count_approved_neighbors", "Percorra os dados em um laço e use o nome do ponteiro de função para chamar a operação sobre os elementos selecionados.", "Loop over the inputs and call the function pointer by name on the selected elements."),
)

PRIMEIRAS = {nome: (pt, en) for nomes, pt, en in ABORDAGENS for nome in nomes.split()}


def dicas_para(exercicio, idioma="pt"):
    nome = {"ft_atoi_exam": "parse_ascii_decimal", "ft_split_exam": "ft_split"}.get(exercicio.nome, exercicio.nome)
    pistas = PISTAS.get(nome)
    if pistas is None:
        primeira = PRIMEIRAS.get(exercicio.nome)
        if primeira is None:
            if "read" in exercicio.permitidas:
                primeira = (
                    "Declare um buffer char[] e guarde em ssize_t a quantidade que read(0, ...) leu. Percorra apenas esses bytes.",
                    "Declare a char[] buffer and store the number of bytes read by read(0, ...) in a ssize_t. Process only those bytes.",
                )
            elif "malloc" in exercicio.permitidas:
                primeira = (
                    "Calcule o número de elementos antes de chamar malloc e verifique se o ponteiro retornado é NULL.",
                    "Calculate the number of elements before calling malloc and check for a NULL pointer.",
                )
            elif not exercicio.prototipo and "write" in exercicio.permitidas:
                primeira = (
                    "Use int main(int argc, char **argv). Verifique argc antes de acessar argv[1] e use write(1, ...) para enviar a saída ao terminal.",
                    "Use int main(int argc, char **argv). Check argc before reading argv[1] and use write(1, ...) for terminal output.",
                )
            elif "char *" in exercicio.prototipo:
                primeira = (
                    "Percorra o texto com um ponteiro char * ou um índice inteiro. Teste o byte '\\0' antes de avançar.",
                    "Walk the text with a char * pointer or an integer index. Check for '\\0' before moving forward.",
                )
            elif "*" in exercicio.prototipo:
                primeira = (
                    "Use um índice inteiro no while para ler os elementos um por um. Teste o tamanho antes de acessar cada posição.",
                    "Use an integer index in a while loop to read one element at a time. Check the length before accessing each position.",
                )
            else:
                primeira = (
                    "Use um int para guardar o resultado parcial e atualize-o dentro do laço ou condição antes de retornar.",
                    "Use an int for the intermediate result and update it inside the loop or condition before returning.",
                )
        segunda = (
            ("Use 1 como descritor de write. Conte os bytes escritos, inclusive '\\n' se o enunciado pedir.",
             "Use 1 as the write descriptor. Count the emitted bytes, including '\\n' if the prompt asks for it.")
            if "write" in exercicio.permitidas else (
                "Trate o limite antes de acessar a próxima posição. Um vetor vazio pode exigir retorno antes de ler seu primeiro elemento.",
                "Check the boundary before reading the next position. An empty array may require returning before reading the first element.",
            )
        )
        pistas = (primeira, segunda)
    return tuple(pista[0 if idioma == "pt" else 1] for pista in pistas)


def paginas_de_dicas(exercicio, idioma="pt"):
    pistas = dicas_para(exercicio, idioma)
    detalhes = caracteristicas_para(exercicio, idioma)
    tamanhos = tuple(accumulate(map(len, detalhes)))
    blocos = (detalhes,)
    if len(pistas) > 1 and len(detalhes) > 1 and tamanhos[-1] > 300:
        metade = tamanhos[-1] / 2
        corte = min(range(1, len(detalhes)), key=lambda i: abs(tamanhos[i - 1] - metade))
        blocos = (detalhes[:corte], detalhes[corte:])
    return tuple(zip_longest(pistas, blocos, fillvalue=()))
