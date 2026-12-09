"""Detalhes dos contratos que merecem atenção durante o treino."""

import re

# As variantes das listas e do exame têm chaves próprias quando o contrato muda.
ESPECIFICAS = {
    "ft_atoi": (
        "Base fixa 10. Pule espaços em branco iniciais e leia todos os sinais consecutivos. Em “---+42kg”, três sinais de menos dão -42.",
        "Fixed base 10. Skip leading whitespace and read all consecutive signs. In “---+42kg”, three minus signs give -42.",
        "A correção deste exercício usa resultados que cabem em int. Pode dispensar uma resposta para valores fora da faixa e preservar INT_MIN usando um acumulador mais largo.",
        "This exercise grades results that fit in int. You can skip out-of-range handling and preserve INT_MIN by using a wider accumulator.",
    ),
    "ft_atoi_base": (
        "A posição no alfabeto define o dígito e o comprimento define a base. Em “xy”, “y” vale 1. Maiúsculas e minúsculas são símbolos distintos.",
        "The position in the alphabet gives the digit and its length gives the base. In “xy”, “y” is 1. Uppercase and lowercase letters are distinct symbols.",
        "Use as mesmas regras de espaços e sinais de ft_atoi. Uma base com menos de dois símbolos, repetição, sinal ou espaço em branco retorna 0.",
        "Use the same whitespace and sign rules as ft_atoi. Return 0 for a base with fewer than two symbols, duplicates, signs, or whitespace.",
        "Como em ft_atoi, a correção usa resultados representáveis em int. Pode dispensar a detecção de overflow neste exercício.",
        "As in ft_atoi, the grader uses results that fit in int. You can skip overflow detection for this exercise.",
    ),
    "ft_atoi_base_exam": (
        "str_base é um número de 2 a 16. Os dígitos são 0–9 e A–F/a–f, com o mesmo valor para as duas caixas. Um dígito de valor igual à base já encerra a leitura.",
        "str_base is a number from 2 to 16. Digits are 0–9 and A–F/a–f, with either case giving the same value. A digit equal to the base already ends parsing.",
        "Reconheça apenas um “-” na primeira posição. Espaço inicial e “+” encerram a leitura. A correção usa resultados representáveis em int, então pode dispensar a detecção de overflow.",
        "Recognize a single “-” in the first position only. Leading whitespace and “+” end parsing. The grader uses results that fit in int, so you can skip overflow detection.",
    ),
    "parse_ascii_decimal": (
        "Aqui, consuma apenas um sinal opcional. A entrada “--42” dá 0. O resultado cabe em int, incluindo INT_MIN. Se acumular a magnitude positiva, use um tipo mais largo.",
        "Consume a single optional sign. Input “--42” gives 0. The result fits in int, including INT_MIN. If accumulating a positive magnitude, use a wider type.",
    ),
    "read_signed_decimal": (
        "O prefixo aceita um único sinal depois dos espaços. Um sinal sem dígitos dá 0. O resultado é garantido dentro de int, incluindo o mínimo representável.",
        "The prefix accepts a single sign after whitespace. A sign without digits gives 0. The result is guaranteed to fit in int, including its minimum value.",
    ),
    "read_decimal_after_tabs": (
        "Só espaço e tabulação são ignorados antes do sinal único. Uma quebra de linha na primeira posição interrompe a leitura. O resultado cabe em int.",
        "Only space and tab are skipped before the single sign. A newline in the first position stops parsing. The result fits in int.",
    ),
    "read_with_alphabet": (
        "Aceite um único sinal e pare no primeiro símbolo fora do alfabeto. Controles ASCII invalidam o alfabeto, além de espaços, sinais e duplicatas. O valor cabe em int.",
        "Accept a single sign and stop at the first symbol outside the alphabet. ASCII control bytes invalidate the alphabet, as do spaces, signs, and duplicates. The result fits in int.",
    ),
    "read_octal_digits": (
        "“8” e “9” são inválidos em octal. Em “1782”, só “17” é lido e o retorno é 15. O valor cabe em unsigned int.",
        "“8” and “9” are invalid in octal. For “1782”, only “17” is read and the result is 15. The value fits in unsigned int.",
    ),
    "ft_putnbr_base": (
        "O primeiro símbolo é o zero, então 0 na base “ab” imprime “a”. Esta versão permite espaço como símbolo. Com base inválida, a saída fica vazia.",
        "The first symbol represents zero, so 0 in base “ab” prints “a”. This version allows space as a digit. An invalid base produces empty output.",
        "Todo int é aceito. Trate INT_MIN antes de trocar o sinal da magnitude.",
        "Every int is accepted. Handle INT_MIN before negating its magnitude.",
    ),
    "ft_convert_base": (
        "Valide os dois alfabetos com as regras de ft_atoi_base. Entrada sem dígitos vira o símbolo zero da base de saída. Base inválida retorna NULL.",
        "Validate both alphabets under the ft_atoi_base rules. Input without digits becomes the target alphabet's zero symbol. An invalid base returns NULL.",
        "O sinal da entrada vem da paridade dos sinais de menos. Na saída, escreva apenas um “-” se o valor for negativo e reserve espaço para o terminador.",
        "The sign of the input depends on the parity of the minus signs. In the output, emit a single “-” for a negative value and reserve space for the terminator.",
    ),
    "ft_putnbr": (
        "Zero imprime um dígito. INT_MIN é válido e seu módulo excede INT_MAX. Converta para um tipo mais largo antes de trocar o sinal.",
        "Zero prints one digit. INT_MIN is valid and its magnitude exceeds INT_MAX. Convert to a wider type before negating it.",
    ),
    "format_decimal": (
        "Reserve espaço para menos, dígitos e terminador. Zero ocupa um dígito. O valor -2147483648 é válido e pede cuidado ao calcular a magnitude positiva.",
        "Reserve room for the minus sign, digits, and terminator. Zero uses one digit. The valid value -2147483648 requires care when finding its positive magnitude.",
    ),
    "ft_itoa_base": (
        "Apenas em base 10 um negativo recebe “-”. Nas outras bases, a conversão para unsigned int vem antes da extração dos dígitos. Em 32 bits, -1 em base 16 dá “FFFFFFFF”.",
        "Only base 10 uses “-” for a negative value. In other bases, convert to unsigned int before extracting digits. With 32 bits, -1 in base 16 gives “FFFFFFFF”.",
    ),
    "format_integer_base": (
        "Use minúsculas e preserve o sinal em todas as bases válidas. Por exemplo, -31 em base 16 vira “-1f”. A magnitude de INT_MIN merece o mesmo cuidado em qualquer base.",
        "Use lowercase and preserve the sign in every valid base. For example, -31 in base 16 becomes “-1f”. The magnitude of INT_MIN needs the same care in every base.",
    ),
    "evaluate_rpn": (
        "“-3” é um operando e “-” sozinho é um operador. Faça a conta num tipo mais largo e verifique se cabe em int. Divisão por zero, operandos fora da faixa e resultados fora da faixa dão Error.",
        "“-3” is an operand and “-” alone is an operator. Compute in a wider type and check that the result fits in int. Division by zero, out-of-range operands, and out-of-range results give Error.",
    ),
    "rpn_calc": (
        "Em “10 3 -”, o 3 é retirado primeiro da pilha e fica à direita. No fim, deve sobrar exatamente um valor. O simulador trata divisão por zero e valores fora da faixa de int como Error.",
        "In “10 3 -”, pop 3 first and use it on the right. Exactly one value must remain. The simulator treats division by zero and values outside int as Error.",
    ),
    "ft_iterative_factorial": (
        "A correção usa fatoriais representáveis em int. Pode dispensar a detecção dos maiores. Resolva com laço e inicialize o produto em 1 para que 0! seja 1.",
        "The grader uses factorials that fit in int. You can skip overflow detection. Use a loop with a product initially set to 1 so that 0! is 1.",
    ),
    "ft_recursive_factorial": (
        "A correção usa fatoriais representáveis em int. Pode dispensar a detecção dos maiores. A recursão termina em 0 ou 1, ambos com resultado 1. Uma entrada negativa retorna 0.",
        "The grader uses factorials that fit in int. You can skip overflow detection. Recursion stops at 0 or 1, both giving 1. Negative input returns 0.",
    ),
    "factorial_loop": (
        "Aqui o limite faz parte do contrato. Retorne 0 para n abaixo de 0 ou acima de 12 antes de multiplicar.",
        "Here the limit is part of the contract. Return 0 for n below 0 or above 12 before multiplying.",
    ),
    "factorial_recursive": (
        "Trate n fora de 0 a 12 antes da chamada recursiva. Depois, 0! e 1! encerram a recursão com resultado 1.",
        "Handle n outside 0 through 12 before recursing. After that, 0! and 1! stop the recursion with a result of 1.",
    ),
    "ft_iterative_power": (
        "Resolva com laço. Expoente negativo retorna 0 e expoente zero retorna 1, inclusive em 0 elevado a 0. A correção usa potências representáveis em int.",
        "Use a loop. A negative exponent gives 0 and exponent zero gives 1, including 0 to the power of 0. The grader uses powers that fit in int.",
    ),
    "ft_recursive_power": (
        "Diminua o expoente na chamada recursiva. Expoente negativo retorna 0 e expoente zero retorna 1, inclusive para base zero. A correção usa potências representáveis em int.",
        "Decrease the exponent in the recursive call. A negative exponent gives 0 and exponent zero gives 1, even for base zero. The grader uses powers that fit in int.",
    ),
    "power_loop": (
        "Os produtos intermediários cabem em int por contrato. Expoente zero devolve 1 imediatamente. Para expoente positivo, multiplique uma vez por passo do laço.",
        "Intermediate products fit in int by contract. Exponent zero immediately returns 1. For a positive exponent, multiply once per loop iteration.",
    ),
    "power_recursive": (
        "Os produtos intermediários cabem em int por contrato. Retorne para expoente negativo ou zero antes de chamar a função para um expoente menor.",
        "Intermediate products fit in int by contract. Return for negative or zero exponents before recursing with a smaller exponent.",
    ),
    "double_factorial_loop": (
        "O laço desce de dois em dois, preservando a paridade de n. Confira 0 e 1 e rejeite entradas fora de 0 a 19 antes das multiplicações.",
        "The loop steps down by two, preserving the parity of n. Handle 0 and 1, and reject values outside 0 through 19 before multiplying.",
    ),
    "double_factorial_recursive": (
        "A chamada seguinte recebe n - 2. As bases 0 e 1 garantem a parada para as duas paridades. Entradas fora de 0 a 19 dão 0.",
        "The next call takes n - 2. Base cases 0 and 1 stop both parities. Inputs outside 0 through 19 give 0.",
    ),
    "two_power_loop": (
        "O resultado para n = 31 é 2147483648. Use unsigned int desde o início das multiplicações.",
        "The result for n = 31 is 2147483648. Use unsigned int from the start of the multiplication.",
    ),
    "two_power_recursive": (
        "O caso base é 2 elevado a 0, que vale 1. Use unsigned int no retorno e no cálculo, pois 2 elevado a 31 não cabe em int de 32 bits.",
        "The base case is 2 to the power of 0, which gives 1. Use unsigned int in the return and calculation because 2 to the power of 31 exceeds a 32-bit signed int.",
    ),
    "ft_fibonacci": (
        "Índice começa em 0. Retorne -1 para índice negativo e use 0 e 1 como bases da recursão. Os termos cobrados cabem em int.",
        "Indexing starts at 0. Return -1 for a negative index and use 0 and 1 as the recursion bases. Graded terms fit in int.",
    ),
    "ft_sqrt": (
        "25 retorna 5 e 26 retorna 0. Evite overflow na condição de busca usando um tipo mais largo antes de multiplicar candidato por candidato.",
        "25 returns 5 and 26 returns 0. Avoid overflow in the search condition by widening before multiplying the candidate by itself.",
    ),
    "exact_square_root": (
        "Aqui 26 e números negativos retornam -1. Zero tem raiz exata e retorna 0. Compare quadrados usando um tipo mais largo.",
        "Here 26 and negative numbers return -1. Zero has an exact root and returns 0. Compare squares using a wider type.",
    ),
    "integer_square_floor": (
        "Para 26, devolva 5, o maior candidato com quadrado de até 26. Evite overflow ao calcular o quadrado durante a busca.",
        "For 26, return 5, the largest candidate whose square is at most 26. Avoid overflow when computing the square during the search.",
    ),
    "ft_is_prime": (
        "0 e 1 não são primos e 2 é primo. INT_MAX também aparece no treino, então evite calcular divisor × divisor em int.",
        "0 and 1 are not prime, and 2 is prime. INT_MAX also appears in practice, so avoid computing divisor × divisor as int.",
    ),
    "ft_find_next_prime": (
        "A busca inclui a própria entrada. Se ela já é prima, devolva-a sem incrementar. Comece por 2 se o valor for menor.",
        "Include the input in the search. If it is already prime, return it before incrementing. Start at 2 if it is smaller.",
    ),
    "previous_prime": (
        "A busca é estrita. Para 11, comece em 10 e devolva 7. Para entradas até 2, devolva 0.",
        "The search is strict. For 11, start at 10 and return 7. For inputs at most 2, return 0.",
    ),
    "ft_ten_queens_puzzle": (
        "Uma posição do vetor corresponde a uma coluna e o dígito identifica a linha. Tente as linhas de 0 a 9 em cada coluna para produzir a ordem pedida.",
        "Each array position represents a column and the digit identifies the row. Try rows 0 through 9 in each column to produce the required order.",
    ),
    "is_decimal_palindrome": (
        "Inverter todos os dígitos em int pode estourar mesmo com uma entrada válida. Compare as pontas ou inverta apenas metade dos dígitos.",
        "Reversing every digit in an int can overflow even for valid input. Compare the ends or reverse only half the digits.",
    ),
    "add_decimal_strings": (
        "Duzentos e cinquenta e seis dígitos não cabem em um tipo inteiro de C. Some ou subtraia por dígito e normalize resultados como “-0” para “0”.",
        "Two hundred and fifty-six digits do not fit in a C integer type. Add or subtract one digit at a time and normalize results such as “-0” to “0”.",
    ),
    "first_steep_drop": (
        "A diferença entre duas leituras válidas pode exceder int. Converta uma delas para um tipo mais largo antes de subtrair. Uma queda igual ao limite não conta.",
        "The difference between two valid readings can exceed int. Widen one operand before subtracting. A drop equal to the limit does not count.",
    ),
    "packing_boxes": (
        "Valide a capacidade antes de dividir. Para arredondar para cima, verifique o resto depois da divisão. Isso evita somar capacidade - 1 a uma entrada grande.",
        "Validate the capacity before dividing. Round up by checking the remainder after division. This avoids adding capacity - 1 to a large input.",
    ),
    "ft_strncpy": (
        "Confira três casos: n = 0 deixa o destino intacto, src curta exige zeros até completar n e src com n bytes ou mais pode deixar o destino sem terminador.",
        "Check three cases: n = 0 leaves the destination untouched, short src requires zero padding up to n, and src with at least n bytes can leave the destination unterminated.",
    ),
    "ft_strcpy": (
        "Copie o terminador mesmo quando src estiver vazia. O retorno aponta para o começo do destino, mesmo se você avançou o ponteiro usado na cópia.",
        "Copy the terminator even if src is empty. Return the original start of the destination even if the copy pointer moved.",
    ),
    "ft_strcapitalize": (
        "Dígitos integram a palavra. Em “42ABC”, a primeira posição é um dígito, então o resultado é “42abc”. Um hífen inicia outra palavra.",
        "Digits are part of a word. In “42ABC”, the first position is a digit, so the result is “42abc”. A hyphen starts a new word.",
    ),
    "ft_strlcpy": (
        "O retorno é o comprimento que você tentou copiar, mesmo sob truncamento. Com size = 1, cabe só o terminador. Com size = 0, o destino fica intacto.",
        "Return the length you tried to copy even after truncation. With size = 1, only the terminator fits. With size = 0, the destination stays untouched.",
    ),
    "ft_strcmp": (
        "Na primeira diferença, compare os bytes como unsigned char. Se uma cadeia é prefixo da outra, o primeiro byte diferente inclui o terminador.",
        "At the first difference, compare bytes as unsigned char. If one string is a prefix of the other, the first differing pair includes a terminator.",
    ),
    "ft_strncmp": (
        "Com n = 0, o resultado é 0 sem ler os ponteiros. Com n positivo, compare como unsigned char e pare na primeira diferença ou no terminador.",
        "With n = 0, return 0 without reading through the pointers. For larger n, compare as unsigned char and stop at the first difference or terminator.",
    ),
    "ft_strncat": (
        "nb limita a cópia a partir de src. Mesmo se a cópia atingir nb, acrescente o terminador após o novo final de dest.",
        "nb limits the copy from src. Even if the copy reaches nb, append a terminator at the new end of dest.",
    ),
    "ft_strlcat": (
        "Procure o terminador de dest dentro de size. Se não o encontrar, devolva size mais o comprimento de src e preserve dest. Se o encontrar, o retorno ainda conta todo src.",
        "Look for the dest terminator within size. If absent, return size plus the length of src and leave dest alone. If present, the return value still counts all of src.",
    ),
    "ft_strstr": (
        "Uma busca vazia dá o próprio ponteiro str. Depois de um casamento parcial que falhou, siga para a próxima posição inicial para permitir ocorrências sobrepostas.",
        "An empty needle gives the original str pointer. After a partial match fails, move to the next starting position to allow overlaps.",
    ),
    "ft_putstr_non_printable": (
        "Para um byte como 0x09, escreva uma barra invertida e exatamente dois dígitos hexadecimais minúsculos. O zero que termina a cadeia fica fora da saída.",
        "For a byte such as 0x09, write a backslash and exactly two lowercase hexadecimal digits. The zero terminating the string is outside the output.",
    ),
    "ft_print_memory": (
        "Os dados são bytes contados por size. Um byte nulo vira ponto na coluna ASCII e a leitura continua. size = 0 produz saída vazia. Retorne o endereço original.",
        "The data consists of size counted bytes. A null byte becomes a dot in the ASCII column and scanning continues. size = 0 produces no output. Return the original address.",
    ),
    "print_memory": (
        "Faça a coluna hexadecimal ocupar 40 caracteres mesmo na última linha incompleta. Ao contrário da versão C02, a saída começa pelos bytes hexadecimais, sem coluna de endereços.",
        "Make the hex column 40 characters wide even on the final short row. Unlike the C02 version, the output starts with the hexadecimal bytes, without an address column.",
    ),
    "ft_ultimate_div_mod": (
        "Salve o quociente e o resto antes de gravar em a ou b. Assim, o resto ainda usa o dividendo e o divisor originais.",
        "Save the quotient and remainder before writing to a or b. That keeps the original dividend and divisor available for the remainder.",
    ),
    "ft_range": (
        "O intervalo é [min, max). Se min = max, retorne NULL. Na versão do exame, os dois extremos entram no vetor.",
        "The range is [min, max). When min = max, return NULL. The exam version includes both endpoints.",
    ),
    "ft_range_exam": (
        "Inclua início e fim, mesmo quando a ordem é decrescente. Com extremos iguais, aloque espaço para um único inteiro.",
        "Include the start and end even when the order is descending. Equal endpoints require space for one integer.",
    ),
    "ft_rrange": (
        "Comece por end e caminhe até start, incluindo ambos. Se end for menor que start, o vetor resultante será crescente.",
        "Start at end and step toward start, including both. If end is smaller than start, the resulting array is ascending.",
    ),
    "ft_ultimate_range": (
        "Use o ponteiro de saída para entregar o vetor. Intervalo vazio grava NULL e retorna 0. Falha de alocação retorna -1.",
        "Use the output pointer to deliver the array. An empty range stores NULL and returns 0. Allocation failure returns -1.",
    ),
    "ft_strjoin": (
        "Os separadores só entram entre vizinhas. Cada cadeia vazia ainda conta como um elemento. Para size = 0, aloque um byte e grave o terminador.",
        "Separators only go between neighboring strings. Each empty string still counts as an element. For size = 0, allocate one byte and write the terminator.",
    ),
    "ft_split": (
        "Cada caractere de charset é um separador independente. Com charset vazio, uma entrada não vazia vira uma única palavra. Separe o terminador de cada palavra do ponteiro NULL que termina o vetor.",
        "Every character in charset is a separate delimiter. An empty charset leaves a nonempty input as one word. Distinguish each word's terminator from the NULL pointer ending the array.",
    ),
    "ft_split_exam": (
        "O exame fixa os separadores em espaço, tabulação e quebra de linha. Uma entrada formada só por separadores produz um vetor alocado que começa com NULL.",
        "The exam fixes the delimiters to space, tab, and newline. Input containing only delimiters produces an allocated array that starts with NULL.",
    ),
    "ft_strs_to_tab": (
        "Cada registro guarda o ponteiro original em str e uma cópia independente em copy. Caso uma alocação falhe no meio, libere as cópias feitas e o vetor.",
        "Each record keeps the original pointer in str and an independent copy in copy. If an allocation fails partway through, free the copies already made and the array.",
    ),
    "ft_show_tab": (
        "A parada é um ponteiro str igual a NULL. Um registro com texto vazio e ponteiro válido ainda produz as três linhas.",
        "Stop on a record whose str pointer is NULL. A record with an empty string and a valid pointer still produces three lines.",
    ),
    "ft_abs.h": (
        "Teste o agrupamento com “ABS(2 - 5) * 2”. Parentetize o parâmetro em cada uso e a expressão completa da macro.",
        "Test grouping with “ABS(2 - 5) * 2”. Parenthesize the parameter at every use and wrap the complete macro expression.",
    ),
    "ft_boolean.h": (
        "EVEN deve aceitar pares negativos e expressões. As duas mensagens terminam com quebra de linha e SUCCESS precisa funcionar como retorno de main.",
        "EVEN must accept negative even numbers and expressions. Both messages end with a newline, and SUCCESS must work as main's return value.",
    ),
    "ft_print_program_name": (
        "Escreva argv[0] exatamente como chegou. Se a chamada foi “./programa”, preserve o prefixo “./”.",
        "Print argv[0] exactly as received. If the invocation was “./program”, preserve the “./” prefix.",
    ),
    "ft_sort_params": (
        "Ordene os ponteiros de argv a partir de 1. Pela ordem ASCII, “A” vem antes de “a” e um prefixo vem antes da cadeia mais longa.",
        "Sort argv pointers starting at 1. In ASCII order, “A” comes before “a” and a prefix comes before its longer string.",
    ),
    "first_word": (
        "Pule espaços e tabs antes da palavra e pare ao encontrar outro separador. Uma cadeia vazia ou composta só de separadores rende apenas a quebra de linha.",
        "Skip spaces and tabs before the word and stop at the next delimiter. An empty or delimiter-only string yields only the newline.",
    ),
    "last_word": (
        "Ignore espaços e tabs do fim antes de localizar a palavra. Uma entrada vazia ou sem palavra gera apenas a quebra de linha.",
        "Skip trailing spaces and tabs before finding the word. Empty or wordless input gives only a newline.",
    ),
    "rev_print": (
        "Comece no último byte antes do terminador. Para uma cadeia vazia, vá direto à quebra de linha, sem acessar a posição anterior ao início.",
        "Start at the last byte before the terminator. For an empty string, go straight to the newline without reading before the start.",
    ),
    "fizzbuzz": (
        "O 15 precisa sair como “fizzbuzz”, em uma única linha. Teste o múltiplo comum antes das condições de 3 e 5.",
        "15 must appear as “fizzbuzz” on one line. Check the common multiple before handling 3 and 5 individually.",
    ),
    "search_and_replace": (
        "Os argumentos de busca e substituição devem ter exatamente um byte cada. Uma busca vazia ou com dois bytes produz somente a quebra.",
        "The search and replacement arguments must each contain exactly one byte. An empty or two-byte search produces only the newline.",
    ),
    "inter": (
        "Use o primeiro texto para definir a ordem. O segundo só decide se o byte pertence à interseção. Uma repetição no primeiro texto dá uma única saída.",
        "The first string sets the order. The second only determines membership in the intersection. A repeated byte in the first string appears once.",
    ),
    "union": (
        "A mesma tabela de vistos continua valendo ao começar o segundo texto. Por exemplo, “ba” e “abx” dão “bax”.",
        "Keep the same seen table when moving to the second string. For example, “ba” and “abx” give “bax”.",
    ),
    "wdmatch": (
        "Casamento por subsequência aceita lacunas e exige posições distintas. Para “aa” em “ab”, um único “a” no segundo texto é insuficiente.",
        "A subsequence match allows gaps and requires distinct positions. For “aa” in “ab”, one “a” in the second string is insufficient.",
    ),
    "hidenp": (
        "O retorno observado é 1 ou 0 impresso. Uma primeira cadeia vazia é subsequência de qualquer segunda cadeia, inclusive vazia.",
        "Print the observed result as 1 or 0. An empty first string is a subsequence of any second string, including an empty one.",
    ),
    "max": (
        "Se todos os elementos forem negativos, o maior também é negativo. Use o primeiro elemento como candidato após tratar len = 0.",
        "If every element is negative, the maximum is negative too. Use the first element as the candidate after handling len = 0.",
    ),
    "is_power_of_two": (
        "Teste zero separadamente porque ele também satisfaz “(n & (n - 1)) == 0”. A potência 2³¹ cabe em unsigned int.",
        "Check zero separately because the bitwise expression “(n & (n - 1)) == 0” also holds for zero. The power 2³¹ fits in unsigned int.",
    ),
    "print_bits": (
        "Mostre também os zeros à esquerda. Para o byte 5, escreva “00000101” e termine após o oitavo caractere.",
        "Include leading zeroes. For byte 5, print “00000101” and end after the eighth character.",
    ),
    "reverse_bits": (
        "Espelhe bits individuais. O bit 0 vai para a posição 7, o bit 1 para a posição 6 e assim por diante. O resultado de 0x01 é 0x80.",
        "Mirror individual bits. Bit 0 moves to position 7, bit 1 to position 6, and so on. For 0x01 the result is 0x80.",
    ),
    "swap_bits": (
        "Troque os grupos de quatro sem inverter o interior de cada grupo. 0x1A vira 0xA1.",
        "Swap the groups of four while preserving the order inside each group. 0x1A becomes 0xA1.",
    ),
    "lcm": (
        "Se um valor for zero, retorne antes de calcular o MDC. Nas outras entradas, divida pelo MDC antes de multiplicar para evitar um produto intermediário maior.",
        "If either value is zero, return before computing the GCD. Otherwise divide by the GCD before multiplying to avoid a larger intermediate product.",
    ),
    "ft_list_remove_if": (
        "O comparador igual a zero indica remoção. Trate múltiplas remoções consecutivas, inclusive na cabeça. Libere o nó e preserve o dado que ele apontava.",
        "A comparator result of zero means removal. Handle consecutive removals, including at the head. Free the node and leave its pointed-to data alone.",
    ),
    "sort_list": (
        "Aqui cmp verdadeiro significa que os elementos já estão na ordem correta. Uma lista que termina em NULL, inclusive vazia, deve devolver sua cabeça atualizada.",
        "Here a true cmp result means the elements are already in the correct order. A NULL-terminated list, including an empty one, must return its updated head.",
    ),
    "fprime": (
        "Um fator pode se repetir, como em “12 → 2*2*3”. O separador só entra entre fatores e a entrada 1 tem saída própria.",
        "A factor can repeat, as in “12 → 2*2*3”. The separator only goes between factors, and input 1 has its own output.",
    ),
    "flood_fill": (
        "Guarde o byte inicial antes de alterar a primeira célula. Confira x com a largura e y com a altura antes de acessar tab[y][x]. A conexão usa os quatro lados.",
        "Save the initial byte before changing the first cell. Check x against width and y against height before accessing tab[y][x]. Connectivity uses the four sides.",
    ),
    "brainfuck": (
        "Separe a posição na fita da posição no código. O “]” que faz par com “[” pode estar depois de vários pares internos. As células são bytes e começam zeradas.",
        "Keep tape and code positions separate. The “]” matching a “[” may come after several inner pairs. Cells are bytes and start at zero.",
    ),
    "rev_wstr": (
        "Inverta a ordem das palavras e preserve a ordem dos bytes dentro de cada uma. A saída normaliza espaços e tabs para um só espaço entre palavras.",
        "Reverse the word order and preserve byte order inside each word. Output normalizes spaces and tabs to one space between words.",
    ),
    "rostring": (
        "Use o primeiro argumento, mesmo se houver outros. Uma palavra única continua no mesmo lugar. Imprima as restantes antes de voltar à primeira.",
        "Use the first argument even if others exist. A single word stays where it is. Print the remaining words before returning to the first.",
    ),
    "biggest_pal": (
        "Em empate de tamanho, escolha a ocorrência mais à direita. Confira palíndromos com centro em um caractere e também entre dois caracteres.",
        "For equal lengths, choose the rightmost occurrence. Check palindromes centered both on a character and between characters.",
    ),
    "cycle_detector": (
        "Compare endereços dos nós, pois dados repetidos podem ocorrer sem ciclo. Se usar dois ponteiros, confira o fim da lista antes de avançar o mais rápido.",
        "Compare node addresses because repeated data can occur without a cycle. If using two pointers, check for the end of the list before advancing the faster one.",
    ),
    "brackets": (
        "O fechamento precisa corresponder ao último símbolo aberto. “([)]” dá Error, mesmo com as quantidades certas. Ignore outros bytes.",
        "Each closing bracket must match the last opening bracket. “([)]” gives Error despite matching counts. Ignore other bytes.",
    ),
    "infin_add": (
        "A quantidade de dígitos não tem limite fixo. Uma soma pode ocupar um dígito a mais que o maior operando. Em sinais opostos, compare os módulos antes de subtrair.",
        "The number of digits has no fixed limit. A sum can take one more digit than the larger operand. With opposite signs, compare magnitudes before subtracting.",
    ),
    "infin_mult": (
        "Não há tipo inteiro fixo que cubra todas as entradas. Um produto pode ocupar a soma dos comprimentos das magnitudes. Propague os transportes por posição e trate zero sem sinal.",
        "No fixed-width integer type covers every input. A product can take the sum of the magnitudes' lengths. Propagate carries by digit and render zero without a sign.",
    ),
    "ft_print_comb": (
        "A desigualdade é estrita. 012 entra na saída, 011 e 210 ficam de fora. Depois de 789, a função termina.",
        "The order is strictly increasing. Include 012 and skip 011 and 210. The function ends after 789.",
    ),
    "ft_print_comb2": (
        "00, 01 e os outros valores abaixo de dez precisam de zero à esquerda. Separe as duplas com vírgula e espaço, até a última, 98 99.",
        "00, 01, and other values below ten need a leading zero. Separate the pairs with a comma and space through the final pair, 98 99.",
    ),
    "ft_print_combn": (
        "Para n = 1, a saída vai de 0 a 9. Para n = 9, o primeiro grupo é 012345678 e o último é 123456789.",
        "For n = 1, output runs from 0 through 9. For n = 9, the first group is 012345678 and the last is 123456789.",
    ),
    "ft_ft": (
        "Altere o inteiro apontado por nbr. A variável ponteiro é recebida por valor.",
        "Modify the integer pointed to by nbr. The pointer variable is passed by value.",
    ),
    "ft_ultimate_ft": (
        "Siga os nove níveis de ponteiro até chegar ao inteiro. A atribuição final deve alterar esse dado, acessível a quem chamou.",
        "Follow the nine pointer levels to the integer. The final assignment changes that value for the caller.",
    ),
    "ft_swap": (
        "Guarde um dos valores antes de sobrescrevê-lo. Se os dois ponteiros indicarem o mesmo inteiro, seu valor deve continuar o mesmo.",
        "Save one of the values before overwriting it. If both pointers refer to the same integer, its value should stay the same.",
    ),
    "ft_div_mod": (
        "Use / para o quociente e % para o resto. Cada resultado vai para um endereço diferente. O quociente de -7 por 3 é -2 e o resto é -1.",
        "Use / for the quotient and % for the remainder. Each result has its own output address. For -7 divided by 3, the quotient is -2 and the remainder is -1.",
    ),
    "ft_rev_int_tab": (
        "Troque as pontas no próprio vetor. Em tamanhos 0 e 1, nenhuma troca é necessária. Para tamanho ímpar, o elemento central fica na mesma posição.",
        "Swap the ends in place. Sizes 0 and 1 need no swaps. For odd sizes, the middle value stays where it is.",
    ),
    "ft_sort_int_tab": (
        "Ordene em ordem crescente no vetor recebido. Do menor ao maior, conserve todas as ocorrências dos valores iguais.",
        "Sort ascending in the supplied array. Keep every occurrence of equal values.",
    ),
    "ft_str_is_alpha": (
        "Teste as faixas A–Z e a–z separadamente. Letras de ambas as caixas podem aparecer juntas. Um único hífen invalida a cadeia.",
        "Check A–Z and a–z separately. Both cases can appear together. A single hyphen invalidates the string.",
    ),
    "ft_str_is_numeric": (
        "A entrada vazia retorna 1. Sinais, pontos e espaços são inválidos mesmo quando aparecem cercados de dígitos.",
        "Empty input returns 1. Signs, periods, and spaces are invalid even when surrounded by digits.",
    ),
    "ft_str_is_lowercase": (
        "A cadeia vazia vale 1. Um espaço ou uma letra maiúscula basta para retornar 0.",
        "The empty string gives 1. A space or an uppercase letter is enough to return 0.",
    ),
    "ft_str_is_uppercase": (
        "A cadeia vazia vale 1. Um dígito ou uma letra minúscula basta para retornar 0.",
        "The empty string gives 1. A digit or a lowercase letter is enough to return 0.",
    ),
    "ft_str_is_printable": (
        "Inclua espaço (32) e til (126) na faixa. Tabulação, quebra de linha e DEL (127) ficam fora dela.",
        "Include space (32) and tilde (126). Tab, newline, and DEL (127) are outside the range.",
    ),
    "ft_strupcase": (
        "Mude apenas a–z. Dígitos, espaços e letras já maiúsculas conservam o byte original.",
        "Change only a–z. Digits, spaces, and letters already uppercase keep their original byte.",
    ),
    "ft_strlowcase": (
        "Mude apenas A–Z. A cópia em outro vetor é desnecessária, pois o retorno deve ser o endereço de entrada.",
        "Change only A–Z. Modify the original array, since the returned pointer must match the input.",
    ),
    "ft_strcat": (
        "Encontre o terminador de dest e use sua posição para copiar o primeiro byte de src. Se src estiver vazia, dest permanece com o mesmo texto.",
        "Find the terminator in dest and use its position to copy the first byte of src. An empty src leaves the same text in dest.",
    ),
    "ft_print_params": (
        "Comece em argv[1]. Um argumento vazio ocupa uma linha vazia. Sem argumentos depois de argv[0], a saída fica vazia.",
        "Start at argv[1]. An empty argument gets its own blank line. With nothing after argv[0], output is empty.",
    ),
    "ft_rev_params": (
        "Comece em argv[argc - 1] e pare depois de argv[1]. Inverta a ordem dos argumentos e preserve os caracteres dentro de cada argumento.",
        "Start at argv[argc - 1] and stop after argv[1]. Reverse the argument order while preserving characters within each argument.",
    ),
    "ft_strdup": (
        "A cópia de uma cadeia vazia ainda precisa de um byte alocado para o terminador. A função retorna um endereço novo em caso de sucesso.",
        "Copying an empty string still requires one allocated byte for the terminator. On success, return a new address.",
    ),
    "ft.h": (
        "Entregue os cinco protótipos no cabeçalho. A proteção é relevante quando o mesmo arquivo entra duas vezes na compilação.",
        "Submit the five prototypes in the header. The guard matters when the same file is included twice.",
    ),
    "ft_point.h": (
        "t_point é o nome do tipo usado por quem inclui o cabeçalho. Os dois campos têm tipo int e x vem antes de y.",
        "t_point is the type name for header users. Both fields are int and x precedes y.",
    ),
    "aff_a": (
        "Com um único argumento, um texto sem a produz só a quebra. A regra muda se faltar ou sobrar argumento, quando sempre sai a.",
        "With one argument, text without a produces only a newline. With a missing or extra argument, always print a.",
    ),
    "aff_first_param": (
        "Leia argv[1] sempre que ele existir. Mesmo com três argumentos, só o primeiro é impresso.",
        "Read argv[1] whenever it exists. Even with three arguments, only the first is printed.",
    ),
    "aff_last_param": (
        "Use argv[argc - 1] apenas quando houver argumento do usuário. Se o último argumento for vazio, imprima só a quebra.",
        "Use argv[argc - 1] only if a user argument exists. If the last argument is empty, print only the newline.",
    ),
    "aff_z": (
        "A saída é sempre o byte z seguido de quebra de linha. Comparar o argumento é desnecessário para este contrato.",
        "Output is always the byte z followed by a newline. The contract requires no argument comparison.",
    ),
    "ft_countdown": (
        "A sequência começa em 9 e inclui 0. Diferentemente de ft_print_numbers, esta saída termina com quebra de linha.",
        "The sequence starts at 9 and includes 0. This exercise ends with a newline, unlike ft_print_numbers.",
    ),
    "maff_alpha": (
        "A sequência começa em aBcD. Alterne a caixa por posição no alfabeto e mantenha a ordem de a a z.",
        "The sequence begins aBcD. Alternate case by position and keep the alphabet in a-to-z order.",
    ),
    "maff_revalpha": (
        "A sequência começa em zYxW. A caixa inicial é minúscula mesmo começando pela última letra.",
        "The sequence begins zYxW. The starting case is lowercase even though it starts on the last letter.",
    ),
    "repeat_alpha": (
        "O cálculo da posição começa em 1 e depende da caixa da letra. “bC!” produz “bbCCC!” antes da quebra de linha.",
        "Letter positions start at 1 and the calculation depends on case. “bC!” produces “bbCCC!” before the newline.",
    ),
    "rot_13": (
        "A rotação volta ao início de cada faixa. “Nz-9” vira “Am-9” e aplicar a mesma transformação duas vezes restaura o texto.",
        "The rotation wraps within each case. “Nz-9” becomes “Am-9”, and applying the same transform twice restores the text.",
    ),
    "rotone": (
        "Trate o fim das duas faixas. z vira a e Z vira A. Um dígito continua sendo o mesmo dígito.",
        "Handle the end of both ranges. z becomes a and Z becomes A. Digits stay unchanged.",
    ),
    "ulstr": (
        "Em “aB-9”, apenas as letras mudam, dando “Ab-9” antes da quebra. Faça uma única conversão por byte.",
        "In “aB-9”, only the letters change, giving “Ab-9” before the newline. Convert each byte at most once.",
    ),
    "alpha_mirror": (
        "A posição espelhada tem a mesma distância da outra ponta. “Abz!” vira “Zya!” com a caixa preservada.",
        "A mirrored position is the same distance from the opposite end. “Abz!” becomes “Zya!” with case preserved.",
    ),
    "do_op": (
        "O operador é o argumento do meio. Em 10 - 3, preserve a ordem para obter 7. Nesta versão, atoi e printf são permitidas.",
        "The operator is the middle argument. For 10 - 3, keep the operand order to get 7. This version allows atoi and printf.",
    ),
    "ft_strrev": (
        "Troque apenas os bytes que precedem o terminador. Para zero ou um caractere, retorne o mesmo ponteiro sem fazer trocas.",
        "Swap only bytes before the terminator. For zero or one character, return the same pointer without swaps.",
    ),
    "add_prime_sum": (
        "O limite é inclusivo. Para 5, a soma inclui 2, 3 e 5. A entrada 1 produz 0 porque não há primos nesse intervalo.",
        "The bound is inclusive. For 5, the sum includes 2, 3, and 5. Input 1 gives 0 because that range contains no primes.",
    ),
    "epur_str": (
        "Uma sequência de espaços e tabs separa duas palavras com um só espaço na saída. Só delimitadores na entrada dão apenas a quebra.",
        "A run of spaces and tabs yields one space between two words. Delimiter-only input gives just the newline.",
    ),
    "expand_str": (
        "O separador da saída é exatamente três espaços, ainda que o original tenha um único tab. Coloque-o somente entre palavras.",
        "The output separator is exactly three spaces even when the original is one tab. Place it only between words.",
    ),
    "ft_list_size": (
        "Conte nós mesmo quando dois deles guardam dados iguais. Use next para avançar até NULL.",
        "Count nodes even if two hold equal values. Follow next until NULL.",
    ),
    "paramsum": (
        "O total é argc - 1. Um argumento vazio ainda conta e dez argumentos precisam de dois dígitos.",
        "The total is argc - 1. An empty argument still counts, and ten arguments need two digits.",
    ),
    "pgcd": (
        "Entradas iguais retornam esse mesmo número. Com o algoritmo de Euclides, pare quando o resto chegar a zero.",
        "Equal inputs return that same number. With Euclid’s algorithm, stop when the remainder reaches zero.",
    ),
    "print_hex": (
        "0 imprime um dígito. Use a–f em minúsculas, sem prefixo 0x. Assim, 16 imprime “10” antes da quebra.",
        "0 prints one digit. Use lowercase a–f and omit the 0x prefix. Thus 16 prints “10” before the newline.",
    ),
    "rstr_capitalizer": (
        "A posição final da palavra é o byte antes de espaço, tab ou fim. Se for pontuação, nenhuma letra dessa palavra precisa ficar maiúscula.",
        "A word’s final position is the byte before space, tab, or the end. If it is punctuation, no letter in that word needs to be uppercase.",
    ),
    "str_capitalizer": (
        "Se a palavra começar com um dígito, deixe as letras seguintes minúsculas. Copie os espaços e tabs exatamente como vieram.",
        "If a word starts with a digit, keep following letters lowercase. Copy spaces and tabs exactly as given.",
    ),
    "tab_mult": (
        "As nove linhas começam em 1 × n e terminam em 9 × n. Na saída use o caractere x, com um espaço de cada lado.",
        "The nine lines start at 1 × n and end at 9 × n. In output, use the character x with a space on each side.",
    ),
    "check_mate": (
        "Bispo e torre só alcançam K se todo o caminho estiver livre. O peão ataca uma linha acima em uma das diagonais, e a rainha combina os movimentos da torre e do bispo.",
        "A bishop or rook reaches K only if its whole path is clear. A pawn attacks one row up diagonally, and the queen combines rook and bishop moves.",
    ),
    "ft_list_foreach": (
        "O callback recebe o dado e é chamado uma vez por nó, inclusive quando há dados iguais. Em uma lista vazia, não há chamadas.",
        "Call the callback once per node with its data, even when values are equal. An empty list makes no calls.",
    ),
    "moment": (
        "Escolha só a maior unidade aplicável. 61 segundos vira “1 minute ago.”, sem acrescentar os segundos restantes.",
        "Choose only the largest applicable unit. 61 seconds becomes “1 minute ago.” without adding the remaining seconds.",
    ),
    "sort_int_tab": (
        "Valores duplicados continuam no vetor depois de ordenar. A entrega do exame recebe size sem sinal, ao contrário da função ft_sort_int_tab.",
        "Duplicate values stay in the array after sorting. The exam function takes an unsigned size, unlike ft_sort_int_tab.",
    ),
    "options": (
        "Repetir uma letra mantém o bit ligado. Use uma máscara sem sinal para imprimir os 32 bits, incluindo os zeros à esquerda.",
        "Repeating a letter keeps its bit set. Use an unsigned mask to print all 32 bits, including leading zeros.",
    ),
    "count_alpha": (
        "Para “bAB!”, b aparece primeiro e soma as caixas b e B. A saída começa por “2b”, mesmo que a venha antes alfabeticamente.",
        "For “bAB!”, b appears first and combines b and B. Output starts with “2b” even though a comes first alphabetically.",
    ),
    "count_island": (
        "X que se tocam só pela diagonal pertencem a ilhas diferentes. Comece a numeração em 0, varrendo linha a linha.",
        "X cells touching only diagonally belong to separate islands. Start numbering at 0 and scan row by row.",
    ),
    "ord_alphlong": (
        "Palavras de mesmo tamanho dividem a linha. Se “Lua” e “lua” empatam na comparação sem caixa, conserve a ordem original e as duas grafias.",
        "Words of equal length share a line. If “Lua” and “lua” tie under case-insensitive comparison, keep their original order and spelling.",
    ),
    "convert_digit_alphabets": (
        "O contrato já garante texto válido, símbolos distintos e valor em unsigned int. O zero da saída é o primeiro símbolo de target, mesmo se ele não for '0'.",
        "The contract guarantees valid text, distinct symbols, and a value that fits in unsigned int. Output zero uses the first target symbol even if it is not '0'.",
    ),
    "write_with_alphabet": (
        "Nesta versão até espaços e controles ASCII invalidam o alfabeto. ft_putnbr_base, da lista oficial, permite espaço como símbolo.",
        "This version rejects an alphabet containing spaces or ASCII control characters. The official ft_putnbr_base exercise allows space as a digit.",
    ),
    "decimal_to_binary_text": (
        "A entrada é decimal válida e cabe em unsigned int. Ignore os zeros à esquerda e devolva só “0” se o valor for zero.",
        "Input is valid decimal and fits in unsigned int. Discard leading zeroes and return just “0” when the value is zero.",
    ),
    "ticket_minutes": (
        "Exija exatamente cinco bytes com dois dígitos de cada lado dos dois-pontos. “24:00” e “12:60” são inválidos, embora tenham o formato certo.",
        "Require exactly five bytes and two digits on each side of the colon. “24:00” and “12:60” are invalid despite matching the format.",
    ),
    "read_badge_suffix": (
        "O bloco de dígitos precisa tocar o fim da cadeia. “A007” vira 7 e “A007x” retorna -1. A garantia de até seis dígitos simplifica o acumulador.",
        "The run of digits must reach the end of the string. “A007” gives 7 and “A007x” returns -1. The six-digit limit simplifies the accumulator.",
    ),
    "split_by_separators": (
        "Separadores consecutivos formam um único intervalo a pular. Com separadores vazios, um texto não vazio vira um item. Sem itens, ainda aloque o ponteiro NULL final.",
        "Consecutive delimiters form a single run to skip. An empty delimiter set leaves nonempty text as one item. With no items, still allocate a slot for the final NULL.",
    ),
    "split_words_and_spaces": (
        "Espaço sempre separa, mesmo quando separators estiver vazio. Uma falha depois de copiar uma palavra exige liberar as alocações anteriores.",
        "A space always splits words, even when separators is empty. If allocation fails after copying a word, free the earlier allocations.",
    ),
    "join_words_with_char": (
        "Textos vazios ainda ocupam uma posição. Para “a”, vazio e “b”, com separador '-', a saída é “a--b”.",
        "Empty strings still occupy a position. Joining “a”, empty, and “b” with '-' gives “a--b”.",
    ),
    "join_nonempty_words": (
        "Pule os textos vazios antes de decidir pelo separador. Para “a”, vazio e “b”, com separador '-', a saída é “a-b”.",
        "Skip empty strings before deciding whether to add a separator. Joining “a”, empty, and “b” with '-' gives “a-b”.",
    ),
    "shift_array_left": (
        "Os elementos que saem pela esquerda voltam pela direita. Para k maior que o tamanho, use k % n, mas teste n = 0 antes do resto.",
        "Elements that move past the left end wrap to the right. For large k, use k % n, but check for n = 0 before taking the remainder.",
    ),
}

# Apenas contratos equivalentes compartilham o mesmo cartão de características.
EQUIVALENTES = {
    "ft_atoi_exam": "parse_ascii_decimal",
    "ft_itoa": "format_decimal",
    "is_power_of_2": "is_power_of_two",
}


def caracteristicas_para(exercicio, idioma="pt"):
    indice = 0 if idioma == "pt" else 1
    detalhes = ESPECIFICAS.get(EQUIVALENTES.get(exercicio.nome, exercicio.nome))
    if detalhes is not None:
        return detalhes[indice::2]

    # Reaproveite os requisitos da lista, sem as anotações sobre o corretor.
    texto = exercicio.pt if indice == 0 else exercicio.en
    frases = re.split(r"(?<!\d\.)(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Þ])", " ".join(texto.split()))
    anotacoes = ("O teste ", "Nos exemplos", "No exemplo", "The grader ", "In the examples", "In the example")
    return tuple(frase for frase in frases if not frase.startswith(anotacoes)) or (frases[0],)
