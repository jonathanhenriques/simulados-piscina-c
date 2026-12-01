# Guia do simulado

Este simulado de terminal para Linux treina exclusivamente exercícios em C. O menu oferece três provas semanais de 4 horas e uma final de 8 horas. O treino deixa escolher qualquer exercício do catálogo, sem nota ou limite de tempo.

## Minha primeira entrega

1. Na raiz do projeto, rode `make`. Entre com usuário `exame` e senha `exame`.
2. Escolha **Treinar um exercício** e escreva `hello`.
3. Leia o enunciado. Abra outro terminal, execute o comando `cd` mostrado e salve a solução como `hello.c`.
4. No terminal do exercício, você pode compilar e rodar por conta própria.

   ```sh
   gcc -Wall -Wextra -Werror hello.c -o hello
   ./hello
   ```

5. Volte ao terminal do simulado e digite `grademe`. O resultado aparece imediatamente após a correção. Se houver falha, ajuste e salve o arquivo em `rendu/` antes de tentar de novo.

Para um enunciado que pede uma função, entregue a implementação com o protótipo indicado. O corretor acrescenta o próprio `main` de teste.

## Comandos da sessão

| Comando | Ação |
| --- | --- |
| `subject` | Mostra o enunciado atual. |
| `subject pt` ou `subject en` | Seleciona e mostra o idioma do enunciado. |
| `grademe` | Compila e corrige os arquivos salvos em `rendu/`. |
| `trace` | Mostra o resultado da última correção na sessão. |
| `status` | Mostra nota, exercício, tempo restante e caminhos das pastas. |
| `finish` | Encerra e exibe o resultado da sessão. |
| `exit` | Volta ao menu e preserva a sessão. |
| `help` | Mostra a lista de comandos no terminal. |

## Como ler o trace

- **Arquivo ausente.** Confira o caminho, o nome e a extensão que o enunciado pede.
- **Erro de compilação.** Abra o arquivo na linha e na coluna indicadas. O trace traz uma orientação e o diagnóstico do GCC.
- **Saída diferente.** Rode com a entrada exibida e compare esperado e recebido. `\n` identifica quebra de linha, `\t` identifica tabulação. A posição indicada é na saída do programa.
- **Falha durante a execução.** Reproduza o caso e confira a mensagem. Um erro de segmentação costuma indicar acesso inválido à memória. Um tempo excedido indica que o processo ainda rodava após o limite.
- **Função fora da lista.** Veja as chamadas encontradas e compare com as funções permitidas no enunciado.

Cada tentativa tem um arquivo próprio em `traces/`. O corretor usa GCC com `-Wall -Wextra -Werror`, valida a interface solicitada, verifica as chamadas externas e compara a saída dos casos de teste. Cada caso admite até três segundos de execução e espera término com código de saída 0.

## Praticar Git fora da prova

Para aprender commit e push, crie um repositório local separado em outro terminal. Os comandos abaixo usam uma pasta temporária e um destino local.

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
git log -1 --oneline
```

No simulado, a entrega continua sendo o arquivo salvo em `rendu/`.

## Onde ficam os arquivos

Cada sessão tem sua própria pasta em `~/.local/share/simulado-piscina/sessoes/`. Se houver um `XDG_DATA_HOME` configurado, o programa usa essa pasta como base. O comando `status` mostra os caminhos completos.

- `subjects/<exercício>/subject.pt.txt` e `subject.en.txt` guardam as duas versões do enunciado.
- `rendu/<exercício>/` é a pasta de trabalho.
- `traces/` mantém os resultados de todas as tentativas.

Você pode retomar sessões pelo menu. O relógio do simulado continua até o prazo enquanto o aplicativo estiver fechado. O prazo vale para o início de cada correção. Sessões concluídas e expiradas preservam os arquivos.

Para usar outra pasta de dados, rode, a partir deste diretório, `python3 -B -m piscina --workspace ~/minhas-provas`.

[Voltar ao projeto](../README.md)
