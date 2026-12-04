# Mergulho C

Projeto independente de treino de C com desafios próprios, disponível no terminal Linux e no navegador.

## Navegador

Acesse o [Mergulho C no GitHub Pages](https://jonathanhenriques.github.io/simulados-piscina-c/). A página abre direto no editor. Em **Treino**, use **Percurso** para escolher um contexto C00–C13 ou um tema do Mergulho C. Combine com **Assunto** e **Dificuldade** ou filtre apenas pelo que quer estudar. Os contextos organizam desafios próprios por competências em uma ordem sugerida. A quantidade de desafios e a cobertura variam. O C09 cobre entregas com vários arquivos e o C10 cobre entrada e saída pelo terminal. O cronômetro do treino mostra o tempo decorrido, sem limite.

Em **Simular exame**, escolha até qual tema vai o conteúdo ou use o catálogo completo. A prova tem cinco horas e sorteia 10 exercícios em dificuldade crescente, incluindo três desafios extras sobre o conteúdo escolhido.

Nos dois modos, escreva ou cole código e consulte **Ver solução**. Use **Compilar** para verificar o arquivo C e **Validar** para rodar os testes. Após a aprovação, use **Próximo exercício** para avançar. O terminal mostra os diagnósticos do Clang com links para a linha e a coluna no editor. Em telas largas, arraste o divisor para ajustar a largura dos painéis.

A aba guarda os rascunhos enquanto estiver aberta e retoma a sessão se a página for recarregada. O prazo continua correndo ao trocar de modo. Ao encerrar o exame, o site descarta a prova salva.

## Linux

Compartilhe a pasta `simulado-piscina-c`. Depois de extrair ou copiar a pasta, entre nela e rode `./exameshell`. Se o arquivo vier sem permissão de execução, use `sh ./exameshell`. O simulador roda direto da pasta e usa Python 3.10 ou mais recente, GCC, binutils e Git. [Instalação e primeiros passos](LEIA-ME.txt)

No menu, escolha **1. Exame** e indique até qual tema vai o conteúdo, de `0` a `13`. Digite `14` para uma prova só com exercícios do tema **Fora dos temas** ou `todos` para usar o catálogo completo. São dez exercícios sorteados em dificuldade crescente, com pelo menos dois fáceis no começo. Para os temas e o catálogo completo, três exercícios são desafios extras dentro do conteúdo escolhido. A prova dura cinco horas e vale dez pontos por acerto. Em **2. Treino**, pratique sem limite de tempo. O treino tradicional sorteia cinco fáceis, quatro médios e um avançado. Em **Escolher temas**, um tema rende quatro exercícios. Com dois a cinco temas, são dois exercícios por tema.

As pastas `subjects/`, `rendu/` e `traces/` ficam juntas em `Documentos/Simulados/p01/`. Digite `subject`, `rendu` ou `trace` no prompt `exam>` para abrir uma nova janela de terminal na pasta correspondente.

Use `./exameshell --exame` para escolher o tema ou indique-o na linha de comando, como em `./exameshell --exame 3`. O comando `./exameshell --treino` aceita o número de um tema, um atalho ou o nome de um exercício, como em `./exameshell --treino ponteiros` ou `./exameshell --treino draw_meter`. No treino, use `dica` para revelar uma pista por vez e `solucao` para ver o código no terminal. No exame, esses comandos aparecem na revisão após o resultado final. A prova e o treino já criam um repositório em `rendu/`. Teste a compilação com o comando mostrado no terminal. O `grademe` corrige o último commit enviado com `git push` ao remoto local da sessão.

No menu de treino, escolha **4. Filtrar por contexto e assunto**. Pressione Enter para deixar uma etapa aberta a todas as opções. Você também pode abrir direto com `./exameshell --contexto C01 --assunto ponteiros --dificuldade facil` ou `./exameshell --assunto recursao`.

Para chamar `exameshell` de qualquer pasta, crie um atalho em `~/.local/bin`. O terminal procura pelo comando nas pastas do `PATH`. Os passos estão no [guia de uso](docs/GUIA.md#no-linux).

### Pacote Linux portátil

O pacote `mergulho-c-linux-x86_64.tar.gz` inclui as dependências do simulador. Abra o `COMECE-AQUI.txt` na raiz da pasta extraída para ver como abrir o simulado e os terminais de trabalho. [Guia rápido do pacote portátil](scripts/linux-portatil/COMECE-AQUI.txt)

Para montar o pacote, use um host x86-64 com Ubuntu 24.04 ou Linux Mint 22, as ferramentas da seção Linux e os cabeçalhos dos pacotes `libc6-dev` e `linux-libc-dev`.

```sh
python3 -B scripts/empacotar_linux.py /tmp/mergulho-c-linux-x86_64.tar.gz
```

[Guia de uso](docs/GUIA.md) · [Exercícios do Linux](docs/EXERCICIOS-LINUX.md) · [Catálogo de desafios](EXERCICIOS.md) · [Contribuir](docs/CONTRIBUINDO.md) · [Publicação](docs/PUBLICACAO.md)

Licença [Apache 2.0](LICENSE). Avisos de atribuição em [NOTICE](NOTICE).

Criado com ❤️ por Jonathan
