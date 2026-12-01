# Como contribuir

A versão em português usa o catálogo em [piscina/banco.py](piscina/banco.py). A distribuição dos exercícios pelas quatro provas fica em `PERFIS`. Os arquivos históricos em `.subjects/` registram o catálogo da base.

## Acrescentar ou atualizar um exercício

1. Escreva os enunciados em português e inglês e informe as funções externas permitidas. Use texto próprio ou com licença de redistribuição. Registre a origem e preserve os avisos de qualquer material incorporado.
2. Adicione casos com valores de entrada e resultados esperados. Cubra pelo menos o caso comum, os limites e os erros previsíveis quando fizerem parte do contrato.
3. Para exercícios de função, informe seu protótipo e um corpo curto de teste que chame a função e escreva os valores que o corretor deve comparar. Use `programa` para os exercícios que pedem `main` e `funcao` para exercícios de protótipo.
4. Se o exercício fizer parte de uma prova, adicione seu nome ao grupo de dificuldade adequado em `PERFIS`.
5. Execute `make test` e faça uma entrega de exemplo pelo menu de treino para verificar os enunciados e o trace.

As durações, a dificuldade e a pontuação são configurações do simulado. Descreva a origem ao propor mudanças nesses parâmetros.
