# Simulado da Piscina em C

Pratique em um terminal Linux com enunciados em português ou inglês e traces que mostram o caso que falhou e o que investigar.

## Rodar

Você precisa de Python 3.10 ou mais recente, GCC, binutils e Make. Em Ubuntu ou Debian, instale as dependências com `sudo apt install python3 gcc binutils make`. Depois, na raiz do projeto, rode `make`.

Use `exam` como usuário e senha. É uma conta fictícia de treino. A opção **Minha primeira entrega** explica como usar dois terminais, salvar o arquivo e interpretar o resultado.

## Modos

| Modo | O que praticar |
| --- | --- |
| **Treinar pelos módulos dos PDFs** | Exercícios autorais por tema, do C00 ao C13, sem tempo e sem nota. |
| **Treinar para os exames semanais** | Exam 00, Exam 01 e Exam 02. Escolha praticar um nível ou fazer a prova cronometrada. |
| **Treinar para o exame final** | Pratique um nível ou faça uma prova cronometrada com progressão até o nível 17. |

No treino sem tempo, o simulador oferece outro exercício do mesmo grupo após três correções malsucedidas, se houver alternativa. Os arquivos anteriores ficam na pasta da sessão.

Em uma prova cronometrada, leia o enunciado em `subjects/`, salve a solução em `rendu/` e digite `grademe`. Cada acerto libera o próximo nível. As notas, durações e divisões de níveis são configurações do simulador.

[Guia de uso](docs/GUIA.md) · [Controle dos exercícios](EXERCICIOS.md) · [Contribuir](docs/CONTRIBUINDO.md)

## Próximas etapas

- [ ] Validar com uma turma local o fluxo de entrada, os comandos, a duração, o formato dos traces e as regras de reenvio.
- [ ] Fazer um piloto no GitHub Pages com alguns exercícios, compilação C no navegador e sessão temporária no dispositivo do aluno.
- [ ] Medir o download do compilador e a correção em máquinas mais lentas antes de expandir o piloto.

[Plano da publicação e hospedagem](docs/PUBLICACAO.md)

Licença [Apache 2.0](LICENSE). Avisos de atribuição em [NOTICE](NOTICE).
