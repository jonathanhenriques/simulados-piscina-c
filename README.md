# Piscina C

Simulado de provas de C com enunciados bilíngues, correção comentada e uma prova guiada de dez minutos para a primeira entrega.

## Navegador

Depois da publicação, abra o [simulador no GitHub Pages](https://jonathanhenriques.github.io/simulados-piscina-c/). Use `exam` como usuário e `exemm` como senha de demonstração. A opção **Primeira entrega** apresenta o enunciado, o editor e o trace em uma sessão de três níveis.

O editor salva o código da sessão neste navegador. Você também pode importar seus arquivos C. Ao encerrar, baixe o ZIP com `subjects/`, `rendu/` e `traces/` para manter uma cópia. As configurações permitem escolher o idioma da interface, o tema, o tamanho do texto e as regras de tentativa.

O botão **Instalar** abre a instalação em navegadores compatíveis ou indica a opção equivalente no menu do navegador. Após a primeira correção com conexão, os arquivos do compilador ficam em cache para uso offline, enquanto o navegador os mantiver.

## Linux

Na raiz do repositório, rode `make` e use o mesmo usuário e senha. Você precisa de Python 3.10 ou mais recente, GCC, binutils e Make. Em Ubuntu ou Debian, instale com `sudo apt install python3 gcc binutils make`.

Os comandos `subject`, `grademe`, `trace`, `status` e `finish` funcionam nos dois ambientes. No Linux, edite os arquivos em `rendu/` com seu editor preferido. Os traces são salvos em `traces/`.

## Modos de treino

| Modo | O que praticar |
| --- | --- |
| **Módulos dos PDFs** | Exercícios autorais por tema, do C00 ao C13, sem tempo e sem nota. |
| **Exames semanais** | Exam 00, Exam 01 e Exam 02. Escolha um nível ou faça a prova cronometrada. |
| **Exame final** | Pratique um nível ou faça a prova cronometrada com progressão até o nível 17. |

Na prática sem tempo, o simulador pode oferecer outro exercício do mesmo grupo após três correções malsucedidas. Na prova cronometrada, cada acerto libera o próximo nível. As notas, durações e divisões de níveis são parâmetros de treino.

[Guia de uso](docs/GUIA.md) · [Controle dos exercícios](EXERCICIOS.md) · [Contribuir](docs/CONTRIBUINDO.md) · [Publicação](docs/PUBLICACAO.md)

Licença [Apache 2.0](LICENSE). Avisos de atribuição em [NOTICE](NOTICE).

Criado com ❤️ por Jonathan
