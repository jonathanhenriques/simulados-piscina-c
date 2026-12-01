# Guia para a primeira sessão

## No navegador

1. Clique em **Começar guia** e entre com usuário `exam` e senha `exam`.
2. Leia em **subjects/** e salve seu código em **rendu/**. Se preferir o VS Code, importe o arquivo salvo nele. Alterne o enunciado entre **PT** e **EN**.
3. Digite `grademe` no terminal e aguarde o resultado. Abra **traces/** para ler os detalhes. `status` mostra as tentativas da sessão. Uma entrega aprovada libera o próximo nível.
4. Baixe o ZIP para guardar o código e os traces. Use `finish` para encerrar.

## No Linux

1. Rode `make` e entre com usuário `exam` e senha `exam`. A opção **Minha primeira entrega** abre a prova guiada de dez minutos.
2. Para começar com um programa curto, escolha **Treinar para os exames semanais**, **Exam 00**, **Praticar um nível sem tempo**, **Nível 3** e `linha_de_onda`.
3. Leia o enunciado. Abra outro terminal, execute o comando `cd` exibido pelo simulador e salve a solução como `linha_de_onda.c`.
4. No terminal do exercício, você pode compilar e rodar por conta própria com `gcc -Wall -Wextra -Werror linha_de_onda.c -o linha_de_onda` e depois `./linha_de_onda`.
5. Volte ao terminal do simulado e digite `grademe`. Se houver falha, leia o trace, corrija e salve o arquivo antes de tentar de novo.

Para um exercício de função, entregue a implementação com o protótipo indicado. O corretor acrescenta o `main` de teste. Quando o enunciado indicar um cabeçalho fornecido, você já o encontrará na pasta do exercício.

## Comandos

| Comando | Ação |
| --- | --- |
| `subject`, `subject pt`, `subject en` | Lê o enunciado e permite alternar o idioma. |
| `grademe` | Corrige os arquivos salvos em `rendu/`. |
| `trace` | Exibe o último resultado desta sessão e o caminho do arquivo. |
| `status` | Mostra progresso, tempo restante e caminhos das pastas. |
| `finish` | Confirma o encerramento e exibe o resultado. |
| `exit` | Volta ao menu e mantém a sessão ativa. |
| `help` | Mostra a lista de comandos. |

## Leia o primeiro erro

- **Arquivo ausente.** Confira a pasta e o nome pedidos. No treino, essa tentativa não conta para a troca de exercício.
- **Erro de compilação.** Abra o arquivo na linha e coluna indicadas. Leia a orientação em português e o diagnóstico do GCC.
- **Saída diferente.** Rode o programa com a mesma entrada. O trace mostra a primeira diferença na saída. `\n` indica quebra de linha e `\t` indica tabulação.
- **Falha durante a execução.** Reproduza o caso indicado. Para um erro de segmentação, comece pelos ponteiros e pelos limites dos vetores. Para tempo excedido, verifique condições de parada e a atualização das variáveis de controle.
- **Função fora da lista.** Veja o nome da chamada e compare com as funções autorizadas no enunciado.

Nos treinos sem tempo, três erros consecutivos permitem escolher outro exercício disponível do mesmo grupo. Você pode continuar no atual. Durante uma prova cronometrada o próximo nível abre ao acertar.

Nos exames cronometrados, o intervalo-base é configurável de zero a 120 segundos. Com a opção progressiva ligada, o intervalo dobra no terceiro erro seguido e ganha mais um intervalo-base a cada erro seguinte, até cinco minutos. Um acerto zera a sequência.

## Arquivos e prazo

As sessões ficam em `~/.local/share/simulado-piscina-c/sessoes/`. Se você usa `XDG_DATA_HOME`, o programa usa essa pasta como base. O comando `status` mostra os caminhos completos de `subjects/`, `rendu/` e `traces/`. Para usar outra pasta, rode `python3 -B -m piscina --workspace ~/minhas-provas`.

O prazo da prova continua enquanto o aplicativo estiver fechado. Uma sessão ativa pode ser retomada pelo menu. Ao concluir, encerrar ou reconhecer a expiração de uma sessão, o simulado remove o estado usado para retomada. Os arquivos de código e traces ficam disponíveis na pasta local da sessão.

## Git como treino separado

Para ensaiar uma entrega com Git, abra outro terminal e crie um repositório temporário. O remoto deste exemplo também fica no seu computador.

```sh
pasta_git_treino=$(mktemp -d)
git init --bare --initial-branch=main "$pasta_git_treino/entregas.git"
git clone "$pasta_git_treino/entregas.git" "$pasta_git_treino/rendu"
cd "$pasta_git_treino/rendu"
printf '%s\n' 'int main(void) { return 0; }' > entrega.c
git status
git add entrega.c
git -c user.name=Treino -c user.email=treino@example.invalid commit -m "Primeira entrega"
git push -u origin main
```
