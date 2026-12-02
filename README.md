# Mergulho C

Simulado de provas de C com correção comentada, disponível no terminal Linux e no navegador.

## Navegador

Acesse o [Mergulho C no GitHub Pages](https://jonathanhenriques.github.io/simulados-piscina-c/). A página abre direto no editor. **Treino** permite escolher o tema e o exercício e mostra o tempo decorrido, sem limite. Em **Simular exame**, escolha até qual lista vai o conteúdo ou use o catálogo completo. A prova tem cinco horas e sorteia 10 exercícios em dificuldade crescente, incluindo três desafios extras sobre o conteúdo escolhido.

Nos dois modos, escreva ou cole código e consulte **Ver solução**. Use **Compilar** para verificar o arquivo C e **Validar** para rodar os testes. Após a aprovação, use **Próximo exercício** para avançar. O terminal mostra os diagnósticos do Clang com links para a linha e a coluna no editor. Em telas largas, arraste o divisor para ajustar a largura dos painéis.

A aba guarda os rascunhos enquanto estiver aberta e retoma a sessão se a página for recarregada. O prazo continua correndo ao trocar de modo. Ao encerrar o exame, o site descarta a prova salva.

## Linux

Compartilhe a pasta `simulado-piscina-c`. Depois de extrair ou copiar a pasta, entre nela e rode `./exameshell`. Se o arquivo vier sem permissão de execução, use `sh ./exameshell`. O simulador roda direto da pasta e usa Python 3.10 ou mais recente, GCC, binutils e Git. [Instalação e primeiros passos](LEIA-ME.txt)

No menu, escolha **1. Exame** para cinco horas de prova e 10 pontos por acerto. Cada prova sorteia três exercícios fáceis, quatro médios e três avançados. Em **2. Treino**, pratique sem limite de tempo. O treino tradicional sorteia cinco fáceis, quatro médios e um avançado. Em **Escolher temas**, um tema rende quatro exercícios. Com dois a cinco temas, são dois exercícios por tema. Para trocar de modo, confirme `finish` e abra o simulador novamente.

As pastas `subjects/`, `rendu/` e `traces/` ficam juntas em `Documentos/Simulados/p01/`. O terminal mostra os caminhos. Abra o enunciado em outro terminal ou editor, crie a subpasta pedida em `rendu/` e salve o código. No terminal da prova, use `status`, `grademe` ou `finish`.

Use `./exameshell --exame` ou `./exameshell --treino` para abrir um modo diretamente. O treino também aceita o nome de um tema, lista ou exercício, como em `./exameshell --treino ponteiros` ou `./exameshell --treino C03`. Digite `solucao` para ver o código no terminal e salvar os arquivos de referência em `solucoes/`. A prova e o treino já criam um repositório em `rendu/`. Teste a compilação com o comando mostrado no terminal. O `grademe` corrige o último commit enviado com `git push` ao remoto local da sessão.

Para chamar `exameshell` de qualquer pasta, crie um atalho em `~/.local/bin`. O terminal procura pelo comando nas pastas do `PATH`. Os passos estão no [guia de uso](docs/GUIA.md#no-linux).

### Pacote Linux portátil

O pacote `mergulho-c-linux-x86_64.tar.gz` inclui as dependências do simulador. Abra o `COMECE-AQUI.txt` na raiz da pasta extraída para ver como abrir o simulado e os terminais de trabalho. [Guia rápido do pacote portátil](scripts/linux-portatil/COMECE-AQUI.txt)

Para montar o pacote, use um host x86-64 com Ubuntu 24.04 ou Linux Mint 22, as ferramentas da seção Linux e os cabeçalhos dos pacotes `libc6-dev` e `linux-libc-dev`.

```sh
python3 -B scripts/empacotar_linux.py /tmp/mergulho-c-linux-x86_64.tar.gz
```

[Guia de uso](docs/GUIA.md) · [Exercícios do Linux](docs/EXERCICIOS-LINUX.md) · [Cobertura do catálogo do navegador](docs/COBERTURA-42-EXAM.md) · [Contribuir](docs/CONTRIBUINDO.md) · [Publicação](docs/PUBLICACAO.md)

Licença [Apache 2.0](LICENSE). Avisos de atribuição em [NOTICE](NOTICE).

Criado com ❤️ por Jonathan
