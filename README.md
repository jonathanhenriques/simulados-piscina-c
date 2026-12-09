# Mergulho C

Projeto independente de treino de C com desafios próprios, disponível no terminal Linux e no navegador.

As **Listas da 42** reúnem os exercícios C00–C08 com nomes em inglês, diretórios `exNN`, arquivos e contratos dos [cadernos públicos de referência](https://ilsyabri.github.io/42-1337-piscine-pool-experience-c-shell/). Os modelos e desafios próprios continuam disponíveis, incluindo os exercícios similares de C09 a C13. Os enunciados do Mergulho C têm versões em português e inglês, exemplos, dicas e soluções.

## Navegador

Acesse o [Mergulho C no GitHub Pages](https://jonathanhenriques.github.io/simulados-piscina-c/). A página abre direto no editor. Em **Treino**, use **Percurso → Listas da 42** para escolher C00 a C08 e seguir pelos exercícios em ordem. Use **Buscar exercício** para abrir um nome como `count_words` ou **Percurso → Estilo de exame** para selecionar um nível. Também há modelos de lista e temas do Mergulho C. Combine com **Assunto** e **Dificuldade**. A troca de dificuldade sorteia um exercício do nível escolhido. Os assuntos incluem `argc`, `argv`, Ponteiros 1 e 2, `while`, saída padrão com `write` e `malloc`. O cronômetro do treino mostra o tempo decorrido, sem limite.

Em **Simular exame**, escolha até qual modelo de lista vai a prova, de C00 a C13. Aguarde o compilador ficar pronto e clique em **Começar prova** para iniciar as cinco horas. Resolva três exercícios fáceis, cinco médios e dois difíceis, nessa ordem.

Nos dois modos, escreva ou cole código. Use **Compilar** para verificar o arquivo C e **Validar** para rodar os testes. Após a aprovação, use **Próximo exercício** para avançar. O terminal mostra os diagnósticos do Clang com links para a linha e a coluna no editor. Arraste o divisor lateral para ajustar os painéis.

A aba guarda os rascunhos e retoma a sessão se a página for recarregada. O prazo continua correndo ao trocar de modo. Use **Rever último exame** para consultar a nota, os traces e as soluções mesmo depois de fechar a página, no mesmo navegador.

Para usar offline, abra o site com internet e faça uma primeira compilação ou aguarde o compilador ficar pronto na tela do exame. O navegador guarda os arquivos necessários. Se o navegador oferecer **Instalar** ou **Adicionar à tela inicial**, use essa opção para abrir pelo ícone do Mergulho C.

Se o download de um arquivo do compilador falhar, o app tenta automaticamente o jsDelivr e o UNPKG, nessa ordem. Ele verifica cada arquivo antes de usá-lo e guarda os arquivos aprovados para as próximas sessões. Se todas as fontes falharem, use **Tentar preparar de novo** no terminal de compilação ou na tela de preparação do exame.

## Linux

Compartilhe a pasta `simulado-piscina-c`. Depois de extrair ou copiar a pasta, entre nela e rode `./exameshell`. Se o arquivo vier sem permissão de execução, use `sh ./exameshell`. O simulador roda direto da pasta e usa Python 3.10 ou mais recente, GCC, binutils e Git. [Instalação e primeiros passos](LEIA-ME.txt)

No menu, escolha **1. Exame** para começar uma prova de cinco horas com dez exercícios. Cada acerto vale dez pontos. Em **2. Treino**, pratique sem limite de tempo.

Em **Treino → Buscar exercício**, digite um nome, como `count_words`, ou parte dele. A busca aceita espaços no lugar de sublinhados e sugere nomes próximos quando não encontra uma correspondência. Aperte Enter com a busca vazia para listar todo o catálogo. Digite o número do exercício para praticá-lo.

Nos submenus, inclusive no catálogo, use `voltar` para retornar à tela anterior, `menu` para abrir o menu principal ou `sair` para fechar. Durante uma sessão, `menu` e `sair` pedem confirmação antes de encerrar o treino ou a prova.

As pastas `subjects/`, `rendu/` e `traces/` ficam juntas em `Documentos/Simulados/p01/`. Digite `subject`, `rendu` ou `trace` no prompt `exam>` para abrir uma nova janela de terminal na pasta correspondente.

Use `./exameshell --lista C07` para treinar uma lista da 42 em ordem. Veja a seleção de exercícios no estilo de exames com `./exameshell --listar-exame`, pratique um nível com `./exameshell --nivel-exame 2` ou abra um exercício com `./exameshell --treino count_words`. As variantes dessas referências têm a indicação **(Exam)** e um identificador próprio, como `ft_atoi_exam`.

Os níveis 0 a 5 seguem as pastas das coleções comunitárias [C-Piscine-exam](https://github.com/ayoub0x1/C-Piscine-exam) e [42exams](https://github.com/DKMR/42exams). **Relatos sem nível confirmado** reúne desafios adicionais que aparecem em [coleções de provas intermediárias](https://github.com/samuelkarani/42-intermediate-exams) e em [relatos de participantes](https://github.com/Evan-Lim/42Piscine).

Use `./exameshell --exame` para começar direto ou passe um recorte, como em `./exameshell --exame 3`. O comando `./exameshell --treino` aceita uma lista como `C01`, o número de um tema, um atalho ou o nome de um exercício, como em `./exameshell --treino ponteiros` ou `./exameshell --treino draw_meter`. No treino, use `dica` para revelar uma pista por vez e `solucao` para ver o código no terminal. No exame, esses comandos aparecem na revisão após o resultado final. A prova e o treino já criam um repositório em `rendu/`. Teste a compilação com o comando mostrado no terminal. O `grademe` mostra os comandos do Git antes da confirmação e corrige o último commit enviado ao remoto local da sessão. No treino, use `pular` para avançar com uma falha registrada.

No treino, abra **Modelos e assuntos** e escolha um número de 0 a 13, como `1` para C01. Aperte Enter para considerar todos em uma etapa. A seleção de dificuldade só aparece quando há mais de um nível disponível. Você também pode abrir direto com `./exameshell --contexto C01 --assunto ponteiros-1 --dificuldade facil` ou `./exameshell --assunto recursao`.

Para chamar `exameshell` de qualquer pasta, crie um atalho em `~/.local/bin`. O terminal procura pelo comando nas pastas do `PATH`. Os passos estão no [guia de uso](docs/GUIA.md#no-linux).

### Pacote Linux portátil

O pacote portátil para Linux x86-64 inclui as dependências do simulador. O nome do arquivo segue o formato `mergulho-c-linux-AAAA-MM-DD-rNN.tar.gz`, com a data e o número da revisão. Após extrair, abra o `COMECE-AQUI.txt` na pasta `mergulho-c` para ver como abrir o simulado e os terminais de trabalho. [Guia rápido do pacote portátil](scripts/linux-portatil/COMECE-AQUI.txt)

Para montar o pacote, use um host x86-64 com Ubuntu 24.04 ou Linux Mint 22, as ferramentas da seção Linux e os cabeçalhos dos pacotes `libc6-dev` e `linux-libc-dev`.

```sh
python3 -B scripts/empacotar_linux.py /tmp/mergulho-c-linux-2026-12-05-r01.tar.gz
```

[Guia de uso](docs/GUIA.md) · [Exercícios do Linux](docs/EXERCICIOS-LINUX.md) · [Catálogo de desafios](EXERCICIOS.md) · [Contribuir](docs/CONTRIBUINDO.md) · [Publicação](docs/PUBLICACAO.md)

Licença [Apache 2.0](LICENSE). Avisos de atribuição em [NOTICE](NOTICE).

Criado com ❤️ por Jonathan
