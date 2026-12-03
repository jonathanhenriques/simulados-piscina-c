# Guia para a primeira sessão

## No navegador

1. Em **Treino**, escolha o tema e o exercício. O cronômetro mostra o tempo no exercício e recomeça ao trocar. Em **Simular exame**, escolha até qual lista quer praticar ou use o catálogo completo. São dez exercícios sorteados em dificuldade crescente, com três desafios fora das listas que usam o conteúdo escolhido. O prazo de cinco horas começa em **Começar prova** e continua correndo ao voltar ao treino ou recarregar a aba.
2. Complete o código inicial ou cole sua entrega do editor de sua preferência. O arquivo fica identificado acima do editor. Com os painéis lado a lado, use **Largura dos painéis**, arraste o divisor vertical ou pressione as setas com um desses controles em foco. Um clique duplo restaura a largura inicial.
3. Clique em **Compilar** para conferir o código ou em **Validar** para rodar os testes. No primeiro uso, o navegador baixa cerca de 27 MB e avisa quando começa a compilar. Clique em `arquivo.c:linha:coluna` no terminal para ir até o ponto indicado. A aba **Trace** mostra os detalhes.
4. No treino, abra **Ver dica** para revelar uma pista por vez ou **Ver solução** para consultar o código de referência. Clique em **Pular exercício** para avançar antes da aprovação. Depois de validar com sucesso, clique em **Próximo exercício**. A correção fecha ao aprovar os dez exercícios, chegar ao fim do prazo ou escolher **Encerrar exame**. O exame em andamento mantém os rascunhos na aba ao recarregar. Quando termina, a revisão libera as dicas e soluções até você sair do exame ou recarregar a página. O navegador descarta a sessão salva do exame assim que a revisão começa.

## No Linux

1. Na raiz do projeto, rode `./exameshell`. Em **1. Exame**, escolha até qual lista quer praticar, de `0` (C00) a `13` (C13). Digite `14` para fazer uma prova só com exercícios fora das listas ou `todos` para usar o catálogo completo. São 10 exercícios em cinco horas. Para passar o recorte direto, use, por exemplo, `./exameshell --exame C03`. Em **2. Treino**, pratique sem limite de tempo. No **Treino tradicional**, são 10 exercícios. Em **Escolher temas**, informe um número para sortear quatro exercícios ou de dois a cinco números separados por vírgulas para sortear dois de cada tema.
2. Abra o arquivo `subject.<exercício>.txt` na pasta indicada pelo terminal. Ele informa o nome do exercício, os arquivos esperados, as funções permitidas e traz exemplos.
3. Crie a subpasta de entrega em `rendu/` com o nome do exercício e salve nela o arquivo indicado. Use o comando com `cc -Wall -Wextra -Werror` mostrado no terminal e só envie a entrega se a compilação terminar sem erros. Para testar uma função sem `main`, use a opção `-c`. O corretor fornece a `main` de teste. Exercícios de programa pedem a `main` na entrega. Se o exercício trouxer um cabeçalho, copie o anexo de `subjects/` para compilar manualmente.
4. Envie os arquivos pelo Git conforme a sequência abaixo. Volte ao simulador, digite `grademe` e confirme com `s`. A espera simulada é de cinco segundos. O terminal mostra **Sucesso** ou **Falha** e indica o caminho do trace. Após a aprovação, pressione Enter para avançar.
5. Use `finish` e confirme para encerrar. O resumo informa modo, tempo usado, acertos, total de tentativas e falhas por nível. Ao terminar o exame, digite o nível para revisar o último resultado, consultar dicas e abrir a solução. O examinador encerra ao pressionar Enter no menu de revisão.

### Abrir de qualquer pasta

Na raiz do projeto, crie um link simbólico para o executável.

```sh
mkdir -p ~/.local/bin
ln -s "$PWD/exameshell" ~/.local/bin/exameshell
```

Se `~/.local/bin` estiver no `PATH`, digite `exameshell` de qualquer pasta. Para incluí-la no terminal atual, rode `export PATH="$HOME/.local/bin:$PATH"`. Se você mover a pasta do simulador, atualize o link para o novo caminho.

| Comando | Ação |
| --- | --- |
| `status` | Atualiza nível, nota, tempo e caminhos. |
| `rendu` | Abre outro terminal em `rendu/`, o repositório de entrega. |
| `trace` | Abre outro terminal em `traces/`, onde ficam os resultados das correções. |
| `subject` | Abre outro terminal em `subjects/`, onde ficam os enunciados. |
| `grademe` | Pede confirmação e corrige o último commit enviado com `git push`. |
| `finish` | Confirma o encerramento e exibe o resultado final. |
| `dica` | Revela a próxima pista do exercício no treino ou na revisão. |
| `solucao` | Exibe a solução e salva os arquivos no treino ou na revisão. |

## Leia o primeiro erro

- **Arquivo ausente.** Confira a pasta e o nome pedidos no enunciado.
- **Erro de compilação.** Abra o arquivo na linha e coluna indicadas. Leia a orientação em português e o diagnóstico do GCC.
- **Saída diferente.** Rode o programa com a mesma entrada. O trace mostra a primeira diferença na saída. `\n` indica quebra de linha e `\t` indica tabulação.
- **Falha durante a execução.** Reproduza o caso indicado. Para um erro de segmentação, comece pelos ponteiros e pelos limites dos vetores. Para tempo excedido, verifique condições de parada e a atualização das variáveis de controle.
- **Função fora da lista.** Veja o nome da chamada e compare com as funções autorizadas no enunciado.

Uma falha mantém o nível e o exercício, e uma aprovação libera o próximo. O corretor usa `-Wall -Wextra -Werror`. Avisos como variável não usada reprovam na compilação. Os gabaritos da web e do Linux compartilham o mesmo código, usam `while` para laços e seguem as permissões do enunciado. A validação usa a compilação, as funções externas permitidas e os testes do exercício. Ela não aplica os limites de formatação da Norminette.

## Arquivos e prazo no Linux

As sessões ficam em `~/Documentos/Simulados/`, com nomes como `p01/` para a primeira prova e `t01/` para o primeiro treino. As numerações são separadas. Cada prova sorteia dez exercícios distintos na abertura e prioriza os que ficaram fora da prova anterior. Para escolher outro local, use `./exameshell --workspace ~/minhas-provas`.

## Entregar com Git

Ao iniciar uma sessão, o simulador já cria um repositório em `rendu/` e configura um remoto local dentro da pasta da sessão. Digite `rendu` no simulador para abrir o terminal de entrega. Depois de salvar o código, envie os arquivos a partir dessa pasta. A sequência abaixo é um exemplo de entrega.

```sh
git add .
git commit -m "Entrega do exercício"
git status
git ls-files
git push
```

Em seguida, digite `grademe` no terminal da prova. O corretor lê o último commit enviado. Use `git status` e `git ls-files` para localizar binários de teste antes de enviar. Se adicionou um `a.out`, execute `git rm --cached -- ft_nome_do_exercicio/a.out` a partir de `rendu/`. Isso retira o binário da entrega e conserva o arquivo no seu computador. Para tentar de novo após uma alteração, faça outro commit e rode `git push`. Ao avançar, mantenha as entregas anteriores e crie a subpasta do exercício novo.

### Mensagens do Git

Para usar a localização em português, se disponível no sistema, rode `LANGUAGE=pt_BR LC_ALL=pt_BR.UTF-8 git status`. Algumas mensagens podem continuar em inglês.

| Mensagem | Significado |
| --- | --- |
| `No commits yet` | Ainda não foi criado um commit no repositório. |
| `Changes to be committed` | Mudanças preparadas para o próximo commit. |
| `Untracked files` | Arquivos que ainda não foram adicionados ao Git. |
| `Your branch is ahead of 'origin/main'` | Existem commits locais a enviar. |

## Exercícios e soluções do Linux

Veja os nomes, a dificuldade e os níveis de sorteio no [catálogo do Linux](EXERCICIOS-LINUX.md).

- `ft_somente_digitos` e `ft_inverter_caixa` praticam argumentos de linha de comando e caracteres.
- `ft_contar_vogais`, `ft_prefixo_ate_ponto`, `ft_ultimo_indice` e `ft_remover_espacos` praticam strings e ponteiros.
- `ft_primeira_linha` e `ft_copiar_prefixo` praticam leitura da entrada padrão e alocação de memória, respectivamente.

Os exercícios pedem tarefas como escrever caracteres, percorrer strings, manipular ponteiros e comparar ou copiar texto. A prova começa com pelo menos dois exercícios fáceis e avança em dificuldade. A opção `14` sorteia dez exercícios do tema **Fora das listas**. As demais sorteiam sete exercícios das listas e três desafios extras compatíveis com o conteúdo escolhido. O treino tradicional sorteia cinco fáceis, quatro médios e um avançado.

A tabela mostra os exercícios inspirados diretamente nas listas C00 a C06, com os dois últimos itens de cada lista excluídos.

| Lista | Itens dos PDFs usados | Exercícios |
| --- | --- | ---: |
| C00 | 00 a 06 | 7 |
| C01 | 00 a 06 | 7 |
| C02 | 00 a 10 | 11 |
| C03 | 00 a 03 | 4 |
| C04 | 00 a 03 | 4 |
| C05 | 00 a 06 | 7 |
| C06 | 00 a 01 | 2 |

Cada exercício tem uma solução verificada. Use `solucao` no treino ou durante a revisão de um exame encerrado. Os arquivos ficam em `solucoes/`, fora de `rendu/`. Com `--solucoes`, o simulador copia o gabarito ao liberar cada exercício no treino, ou ao terminar o exame para os exercícios alcançados.
