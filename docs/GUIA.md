# Guia para a primeira sessão

## No navegador

1. Em **Treino**, escolha o tema e o exercício. O cronômetro mostra o tempo no exercício e recomeça ao trocar. Em **Simular exame**, escolha até qual modelo de lista quer praticar, de C00 a C13. Aguarde a confirmação **Compilador pronto** e clique em **Começar prova**. O prazo de cinco horas continua correndo ao voltar ao treino ou recarregar a aba. A prova reúne três exercícios fáceis, cinco médios e dois difíceis, nessa ordem. Uma aprovação libera o exercício seguinte.
2. Complete o código inicial ou cole sua entrega do editor de sua preferência. O arquivo fica identificado acima do editor. Quando há espaço à esquerda do editor, enunciado e terminal ficam lado a lado. Ao ampliar o editor, o terminal passa para baixo do enunciado. Em telas estreitas, o editor fica depois dos dois painéis. Em telas largas, arraste o divisor vertical para ajustar a largura ou use as setas com o divisor em foco. Um clique duplo no divisor restaura a largura inicial.
3. Clique em **Compilar** para conferir o código ou em **Validar** para rodar os testes. Na primeira preparação, o navegador baixa cerca de 27 MB. Faça isso com internet para poder usar o editor e o corretor offline depois, no mesmo navegador. Clique em `arquivo.c:linha:coluna` no terminal para ir até o ponto indicado. A aba **Trace** mostra os detalhes.
4. No treino, abra **Ver dica** para revelar uma pista ou **Ver solução** para consultar o código. Use **Pular exercício** no treino ou **Próximo exercício** depois de validar com sucesso. O exame termina ao aprovar os dez exercícios, chegar ao fim do prazo ou escolher **Encerrar exame**. Use **Rever último exame** para voltar à nota, à última correção de cada exercício, às dicas e às soluções. A revisão fica salva no mesmo navegador.

## No Linux

1. Na raiz do projeto, rode `./exameshell`. A opção **1. Exame** abre uma prova de cinco horas com dez exercícios e dez pontos por acerto. Em **2. Treino**, abra **Buscar exercício**, digite parte do nome e escolha o número na lista. Aperte Enter com a busca vazia para listar todo o catálogo. Para abrir direto pelo nome, use `./exameshell --treino count_words`. Para escolher um recorte de exame, use, por exemplo, `./exameshell --exame 3`.
2. Abra o arquivo `subject.<exercício>.txt` na pasta indicada pelo terminal. Ele informa o nome do exercício, os arquivos esperados, as funções permitidas e traz exemplos.
3. Crie a subpasta de entrega em `rendu/` com o nome do exercício e salve nela o arquivo indicado. Use o comando com `cc -Wall -Wextra -Werror` indicado no enunciado e no `grademe`. Envie quando a compilação terminar sem erros. Para testar uma função sem `main`, use a opção `-c`. O corretor fornece a `main` de teste. Exercícios de programa pedem a `main` na entrega. Se o exercício trouxer um cabeçalho, copie o anexo de `subjects/` para compilar manualmente.
4. Digite `grademe` no simulador para conferir os passos de entrega. Depois do `git push`, confirme com `s` ou `y`. A espera simulada é de cinco segundos. O terminal mostra **Sucesso** ou **Falha** e indica o caminho do trace. Após a aprovação, pressione Enter para avançar.
5. Use `finish` para encerrar. No treino, use `pular` para avançar com uma falha. O resumo informa o tempo usado, os acertos e as falhas. Ao terminar o treino ou o exame, digite `s` para abrir a revisão e escolha o número do exercício. Use `dica` ou `solucao` e aperte Enter para voltar à lista. Na lista, aperte Enter para sair.

No catálogo e nos demais submenus, digite `voltar` para a tela anterior, `menu` para o menu principal ou `sair` para fechar o simulador. Durante um treino ou uma prova, confirme o encerramento ao usar `menu` ou `sair`.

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

O [catálogo](EXERCICIOS-LINUX.md) apresenta a ordem dos temas do Mergulho C e a dificuldade de cada desafio. Em **Modelos e assuntos**, digite o número de 0 a 13 ou aperte Enter para todos. Depois escolha um assunto como `argc`, `argv` ou `malloc`. Ponteiros e Percorrer listas têm grupos 1 e 2 para praticar em ordem, ambos em Fácil. Os recortes por tema na linha de comando sorteiam sete desafios dos temas escolhidos e três extras compatíveis. O treino variado sorteia cinco fáceis, quatro médios e um difícil.

Cada exercício tem uma solução verificada. Use `solucao` durante o treino ou na revisão final do treino ou do exame. Os arquivos ficam em `solucoes/`, fora de `rendu/`. Com `--solucoes`, o simulador copia o gabarito ao liberar cada exercício no treino, ou ao terminar o exame para os exercícios alcançados.
