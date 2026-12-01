# Simulado da Piscina em C

Simulado independente para praticar as provas em C da Piscina em um terminal Linux. Inclui quatro perfis de prova, 45 exercícios, enunciados em português e inglês, treino sem tempo e traces em português.

## Rodar no Linux

Você precisa de Python 3.10 ou mais recente, GCC, binutils e Make. No Ubuntu ou Debian, instale as dependências com `sudo apt install python3 gcc binutils make`.

Abra um terminal na pasta do projeto e rode o comando abaixo.

```sh
make
```

Use `exame` como usuário e senha. Para começar com orientação, escolha **Minha primeira entrega** e depois abra o exercício **hello** no menu **Treinar um exercício**.

No simulado, leia o enunciado em `subjects/`, salve o código em `rendu/` e digite `grademe` no terminal do simulado. A correção usa o arquivo que está salvo no momento. Todos os resultados ficam em `traces/` dentro da sessão.

O programa funciona offline. A conta é fictícia e vale apenas para este simulado. Os nomes, tempos e pontuações são configurações de prática baseadas no simulador original.

[Guia do aluno e exemplos de correção](examshell/README.md)

## Próximas etapas

- [ ] Testar um piloto no GitHub Pages depois da versão Linux, com um pequeno conjunto de exercícios de C e correção no navegador por WebAssembly.
- [ ] Avaliar a demanda por um pacote Windows portátil após o piloto.

## Créditos e licença

A versão parte do [42-examshell de wkratos](https://github.com/wkratos/42-examshell), que expande o projeto de [jcluzet](https://github.com/JCluzet). Esta branch adapta a ferramenta para a Piscina em C, com interface em português, enunciados e casos de teste escritos para esta versão e um novo corretor. O histórico preserva os arquivos e créditos do projeto original.

[Atribuição](examshell/AUTHORS.md) · [Apache 2.0](examshell/LICENSE) · [Como contribuir](examshell/CONTRIBUTING.md)
